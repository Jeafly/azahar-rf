#!/usr/bin/env python3
"""Merge the Simplified Chinese patch into the Android zh-CN strings.xml.

The target file is edited as text so existing translations, comments and
formatting are preserved.  The operation is idempotent: running it twice
produces byte-identical output.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
EN_STRINGS_PATH = REPO_ROOT / "src/android/app/src/main/res/values/strings.xml"
ZH_STRINGS_PATH = (
    REPO_ROOT / "src/android/app/src/main/res/values-b+zh+CN/strings.xml"
)
PATCH_PATH = REPO_ROOT / "tools/i18n/zh_patch.json"

PATCH_COMMENT = "<!-- zh-CN localization patch -->"
CDATA_PREFIX = "<![CDATA["
CDATA_SUFFIX = "]]>"

# A comment or a complete <string> element.  Comments are matched first so
# anything inside them is ignored.
TOKEN_RE = re.compile(
    r"<!--.*?-->|<string\b([^>]*)>(.*?)</string>",
    re.DOTALL,
)
NAME_RE = re.compile(r'name="([^"]+)"')
HTML_TAG_RE = re.compile(r"</?[A-Za-z][A-Za-z0-9:-]*(?:\s+[^<>]*?)?\s*/?>")
XML_ENTITY_RE = re.compile(r"&(?:amp|lt|gt|quot|apos|#\d+|#x[0-9A-Fa-f]+);")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def parse_strings(text: str) -> list[dict[str, Any]]:
    """Return <string> entries with their offsets in *text*."""
    entries: list[dict[str, Any]] = []
    for match in TOKEN_RE.finditer(text):
        if match.group(0).startswith("<!--"):
            continue
        attrs = match.group(1)
        name_match = NAME_RE.search(attrs)
        if not name_match:
            continue
        entries.append(
            {
                "key": name_match.group(1),
                "start": match.start(),
                "end": match.end(),
                "body_start": match.start(2),
                "body_end": match.end(2),
                "body": match.group(2),
            }
        )
    return entries


def is_cdata(body: str) -> bool:
    stripped = body.strip()
    return stripped.startswith(CDATA_PREFIX) and stripped.endswith(CDATA_SUFFIX)


def escape_text(text: str) -> str:
    """Escape XML markup and Android string quotes in plain text."""
    text = re.sub(
        r"&(?!(?:amp|lt|gt|quot|apos|#\d+|#x[0-9A-Fa-f]+);)", "&amp;", text
    )
    text = text.replace("<", "&lt;").replace(">", "&gt;")
    # Android's string parser treats unescaped quotes as syntax.  Keep already
    # backslash-escaped quotes (for example \" from zh_patch.json) intact.
    text = re.sub(r'(?<!\\)"', r'\\"', text)
    text = re.sub(r"(?<!\\)'", r"\\'", text)
    return text


def escape_non_cdata(text: str) -> str:
    """Escape text while preserving literal HTML tags used by Android."""
    out: list[str] = []
    pos = 0
    for match in HTML_TAG_RE.finditer(text):
        out.append(escape_text(text[pos : match.start()]))
        out.append(match.group(0))
        pos = match.end()
    out.append(escape_text(text[pos:]))
    return "".join(out)


def format_body(zh: str, cdata: bool) -> str:
    if cdata:
        if CDATA_SUFFIX in zh:
            raise ValueError(f"CDATA translation contains {CDATA_SUFFIX!r}: {zh!r}")
        return f"{CDATA_PREFIX}{zh}{CDATA_SUFFIX}"
    return escape_non_cdata(zh)


def main() -> int:
    patch = load_json(PATCH_PATH)
    if not isinstance(patch, list) or not patch:
        print("zh_patch.json must be a non-empty JSON array", file=sys.stderr)
        return 1

    en_text = EN_STRINGS_PATH.read_bytes().decode("utf-8")
    zh_raw = ZH_STRINGS_PATH.read_bytes()
    zh_text = zh_raw.decode("utf-8")

    en_entries = parse_strings(en_text)
    en_order: dict[str, int] = {}
    en_bodies: dict[str, str] = {}
    for index, entry in enumerate(en_entries):
        if entry["key"] in en_order:
            print(f"duplicate English key: {entry['key']}", file=sys.stderr)
            return 1
        en_order[entry["key"]] = index
        en_bodies[entry["key"]] = entry["body"]

    patch_items: list[dict[str, str]] = []
    seen_patch: set[str] = set()
    for index, item in enumerate(patch, 1):
        if not isinstance(item, dict) or set(item) != {"key", "zh"}:
            print(
                f"patch entry {index}: expected exactly key and zh",
                file=sys.stderr,
            )
            return 1
        key = item["key"]
        zh = item["zh"]
        if not isinstance(key, str) or not key or not isinstance(zh, str) or not zh.strip():
            print(f"patch entry {index}: invalid key or empty translation", file=sys.stderr)
            return 1
        if key in seen_patch:
            print(f"patch entry {index}: duplicate key {key!r}", file=sys.stderr)
            return 1
        if key not in en_bodies:
            print(f"patch entry {index}: key {key!r} not found in English strings.xml", file=sys.stderr)
            return 1
        seen_patch.add(key)
        patch_items.append({"key": key, "zh": zh})

    zh_entries = parse_strings(zh_text)
    existing: dict[str, dict[str, Any]] = {}
    for entry in zh_entries:
        if entry["key"] in existing:
            print(f"duplicate Chinese key: {entry['key']}", file=sys.stderr)
            return 1
        existing[entry["key"]] = entry

    newline = "\r\n" if "\r\n" in zh_text else "\n"

    replacements: list[tuple[int, int, str]] = []
    new_items: list[dict[str, str]] = []
    replaced = 0

    for item in patch_items:
        key = item["key"]
        body = format_body(item["zh"], is_cdata(en_bodies[key]))
        entry = existing.get(key)
        if entry is not None:
            replaced += 1
            if entry["body"] != body:
                replacements.append((entry["body_start"], entry["body_end"], body))
        else:
            new_items.append({"key": key, "zh": item["zh"], "body": body})

    new_items.sort(key=lambda item: en_order[item["key"]])

    updated = zh_text
    for start, end, body in sorted(replacements, reverse=True):
        updated = updated[:start] + body + updated[end:]

    if new_items:
        close_pos = updated.rfind("</resources>")
        if close_pos == -1:
            print("</resources> not found in Chinese strings.xml", file=sys.stderr)
            return 1
        line_start = updated.rfind("\n", 0, close_pos) + 1
        closing_indent = updated[line_start:close_pos]

        block_lines: list[str] = []
        if PATCH_COMMENT not in updated:
            block_lines.append(f"{closing_indent}{PATCH_COMMENT}")
        for item in new_items:
            block_lines.append(
                f'{closing_indent}<string name="{item["key"]}">{item["body"]}</string>'
            )
        block = newline.join(block_lines) + newline

        # Insert before the blank line that precedes </resources> when present,
        # keeping the existing trailing layout intact.
        insert_pos = line_start
        blank = newline + newline
        if updated[max(0, line_start - len(blank)) : line_start] == blank:
            insert_pos = line_start - len(newline)
            block = newline + block
        updated = updated[:insert_pos] + block + updated[insert_pos:]

    if updated != zh_text:
        ZH_STRINGS_PATH.write_bytes(updated.encode("utf-8"))

    total = len(parse_strings(updated))
    print(f"新增条数: {len(new_items)}")
    print(f"替换条数: {replaced}")
    print(f"合并后中文条目总数: {total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())