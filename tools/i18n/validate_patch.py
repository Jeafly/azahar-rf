#!/usr/bin/env python3
"""Validate Simplified Chinese patch entries against the English source."""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
ENGLISH_STRINGS_PATH = REPO_ROOT / "src/android/app/src/main/res/values/strings.xml"
PATCH_PATH = REPO_ROOT / "tools/i18n/zh_patch.json"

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


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_english_strings(path: Path) -> dict[str, str]:
    """Load all named English <string> resources from strings.xml."""
    root = ET.parse(path).getroot()
    strings: dict[str, str] = {}

    for element in root:
        if element.tag != "string":
            continue

        key = element.get("name")
        if not key:
            raise ValueError(f"String without a name in {path}")
        if key in strings:
            raise ValueError(f"Duplicate string name {key!r} in {path}")

        # itertext() preserves the text of CDATA and escaped Android markup.
        strings[key] = "".join(element.itertext())

    return strings


def placeholders(text: str) -> Counter[str]:
    return Counter(PLACEHOLDER_RE.findall(text))


def bare_markup_characters(text: str) -> list[str]:
    """Return unescaped &, < or > characters outside HTML tags and XML entities."""
    without_tags = HTML_TAG_RE.sub("", text)
    without_entities = XML_ENTITY_RE.sub("", without_tags)
    return [char for char in without_entities if char in "&<>"]


def validate() -> tuple[int, list[str]]:
    errors: list[str] = []

    try:
        english = load_english_strings(ENGLISH_STRINGS_PATH)
    except (ET.ParseError, OSError, ValueError) as exc:
        return 0, [f"cannot load {ENGLISH_STRINGS_PATH}: {exc}"]

    try:
        patch = load_json(PATCH_PATH)
    except (OSError, json.JSONDecodeError) as exc:
        return 0, [f"cannot load {PATCH_PATH}: {exc}"]

    if not isinstance(patch, list):
        return 0, [f"{PATCH_PATH} must contain a JSON array"]

    seen_keys: set[str] = set()

    for index, item in enumerate(patch, 1):
        if not isinstance(item, dict) or set(item) != {"key", "zh"}:
            errors.append(
                f"entry {index}: expected an object with exactly key and zh"
            )
            continue

        key = item["key"]
        zh = item["zh"]

        if not isinstance(key, str) or not key:
            errors.append(f"entry {index}: key must be a non-empty string")
            continue

        if key in seen_keys:
            errors.append(f"entry {index}: duplicate key {key!r}")
        seen_keys.add(key)

        if not isinstance(zh, str) or not zh.strip():
            errors.append(f"entry {index} ({key}): translation is empty")
            continue

        en = english.get(key)
        if en is None:
            errors.append(
                f"entry {index} ({key}): key does not exist in English strings.xml"
            )
            continue

        en_placeholders = placeholders(en)
        zh_placeholders = placeholders(zh)
        if en_placeholders != zh_placeholders:
            errors.append(
                f"entry {index} ({key}): placeholder mismatch; "
                f"expected {dict(en_placeholders)}, found {dict(zh_placeholders)}"
            )

        bare_characters = bare_markup_characters(zh)
        if bare_characters:
            errors.append(
                f"entry {index} ({key}): unescaped bare markup character(s): "
                + " ".join(bare_characters)
            )

    return len(patch), errors


def main() -> None:
    count, errors = validate()
    if errors:
        print(f"FAILED: {len(errors)} validation error(s)")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)

    print(
        f"PASSED: {count} entries; keys exist in English strings.xml, "
        "translations are non-empty, placeholders match, and markup is escaped"
    )


if __name__ == "__main__":
    sys.exit(main())
