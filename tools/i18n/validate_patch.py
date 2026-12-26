#!/usr/bin/env python3
"""Validate Simplified Chinese patch entries against the English source."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
MISSING_PATH = REPO_ROOT / "tools/i18n/missing.json"
PATCH_PATH = REPO_ROOT / "tools/i18n/zh_patch.json"
DEFAULT_EXPECTED_COUNT = 395

# Android/Java format placeholders such as %s, %1$s, %2$d, %2$tF and %%.
PLACEHOLDER_RE = re.compile(
    r"%(?:\d+\$)?[-#+ 0,(<]*\d*(?:\.\d+)?(?:[bBhHsScCdoxXeEfgGaA%n]|[tT][a-zA-Z])"
)
HTML_TAG_RE = re.compile(
    r"</?[A-Za-z][A-Za-z0-9:-]*(?:\s+[^<>]*?)?\s*/?>"
)
XML_ENTITY_RE = re.compile(
    r"&(?:amp|lt|gt|quot|apos|#\d+|#x[0-9A-Fa-f]+);"
)
LITERAL_NEWLINE_RE = re.compile(r"\\n")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def placeholders(text: str) -> Counter[str]:
    return Counter(PLACEHOLDER_RE.findall(text))


def html_tags(text: str) -> Counter[str]:
    return Counter(HTML_TAG_RE.findall(text))


def bare_markup_characters(text: str) -> list[str]:
    """Return unescaped &, < or > characters outside HTML tags and XML entities."""
    without_tags = HTML_TAG_RE.sub("", text)
    without_entities = XML_ENTITY_RE.sub("", without_tags)
    return [char for char in without_entities if char in "&<>"]


def validate(expected_count: int) -> list[str]:
    errors: list[str] = []

    missing = load_json(MISSING_PATH)
    patch = load_json(PATCH_PATH)

    if not isinstance(missing, list) or len(missing) < expected_count:
        return [f"{MISSING_PATH} must contain at least {expected_count} entries"]

    expected = missing[:expected_count]
    expected_keys = [item["key"] for item in expected]

    if not isinstance(patch, list):
        return [f"{PATCH_PATH} must contain a JSON array"]

    if len(patch) != expected_count:
        errors.append(
            f"zh_patch.json must contain exactly {expected_count} entries; "
            f"found {len(patch)}"
        )

    patch_keys: list[str] = []
    seen_keys: set[str] = set()

    for index, item in enumerate(patch):
        if not isinstance(item, dict) or set(item) != {"key", "zh"}:
            errors.append(
                f"entry {index + 1}: expected an object with exactly key and zh"
            )
            continue

        key = item["key"]
        zh = item["zh"]

        if not isinstance(key, str) or not key:
            errors.append(f"entry {index + 1}: key must be a non-empty string")
            continue

        patch_keys.append(key)
        if key in seen_keys:
            errors.append(f"entry {index + 1}: duplicate key {key!r}")
        seen_keys.add(key)

        if not isinstance(zh, str) or not zh.strip():
            errors.append(f"entry {index + 1} ({key}): translation is empty")
            continue

        if index >= len(expected):
            continue

        expected_key = expected_keys[index]
        if key != expected_key:
            errors.append(
                f"entry {index + 1}: expected key {expected_key!r}, found {key!r}"
            )
            continue

        en = expected[index]["en"]

        en_placeholders = placeholders(en)
        zh_placeholders = placeholders(zh)
        if en_placeholders != zh_placeholders:
            errors.append(
                f"entry {index + 1} ({key}): placeholder mismatch; "
                f"expected {dict(en_placeholders)}, found {dict(zh_placeholders)}"
            )

        en_tags = html_tags(en)
        zh_tags = html_tags(zh)
        if en_tags != zh_tags:
            errors.append(
                f"entry {index + 1} ({key}): HTML tag mismatch; "
                f"expected {dict(en_tags)}, found {dict(zh_tags)}"
            )

        bare_characters = bare_markup_characters(zh)
        if bare_characters:
            errors.append(
                f"entry {index + 1} ({key}): unescaped bare markup character(s): "
                + " ".join(bare_characters)
            )

        en_newlines = len(LITERAL_NEWLINE_RE.findall(en))
        zh_newlines = len(LITERAL_NEWLINE_RE.findall(zh))
        if en_newlines != zh_newlines:
            errors.append(
                f"entry {index + 1} ({key}): literal \\n count mismatch; "
                f"expected {en_newlines}, found {zh_newlines}"
            )

    if len(patch_keys) == expected_count and patch_keys != expected_keys:
        missing_keys = [key for key in expected_keys if key not in patch_keys]
        unexpected_keys = [key for key in patch_keys if key not in expected_keys]
        errors.append(
            "key order/content mismatch: "
            f"missing={missing_keys}, unexpected={unexpected_keys}"
        )

    return errors


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validate Simplified Chinese patch entries against missing.json."
    )
    parser.add_argument(
        "expected_count",
        nargs="?",
        type=int,
        default=DEFAULT_EXPECTED_COUNT,
        help=(
            "number of entries to validate "
            f"(default: {DEFAULT_EXPECTED_COUNT})"
        ),
    )
    args = parser.parse_args()
    if args.expected_count <= 0:
        parser.error("expected_count must be a positive integer")

    errors = validate(args.expected_count)
    if errors:
        print(f"FAILED: {len(errors)} validation error(s)")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)

    print(
        f"PASSED: {args.expected_count} entries; keys/order, non-empty text, "
        "placeholders, HTML/escaping and literal \\n checks are valid"
    )


if __name__ == "__main__":
    sys.exit(main())
