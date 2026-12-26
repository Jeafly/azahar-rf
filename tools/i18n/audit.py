#!/usr/bin/env python3
"""Audit Simplified Chinese Android string translations."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
ENGLISH_STRINGS = REPO_ROOT / "src/android/app/src/main/res/values/strings.xml"
CHINESE_STRINGS = REPO_ROOT / "src/android/app/src/main/res/values-b+zh+CN/strings.xml"
OUTPUT_DIR = Path(__file__).resolve().parent
MISSING_OUTPUT = OUTPUT_DIR / "missing.json"
EXISTING_OUTPUT = OUTPUT_DIR / "existing_zh.json"


def load_strings(path: Path) -> dict[str, str]:
    """Load translatable Android <string> resources in document order."""
    root = ET.parse(path).getroot()
    strings: dict[str, str] = {}

    for element in root:
        if element.tag != "string":
            continue
        if element.get("translatable", "").lower() == "false":
            continue

        key = element.get("name")
        if not key:
            raise ValueError(f"String without a name in {path}")

        if key in strings:
            raise ValueError(f"Duplicate string name {key!r} in {path}")

        # itertext() also handles Android strings that contain markup or CDATA.
        strings[key] = "".join(element.itertext())

    return strings


def write_json(path: Path, data: list[dict[str, str]]) -> None:
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    english = load_strings(ENGLISH_STRINGS)
    chinese = load_strings(CHINESE_STRINGS)

    missing: list[dict[str, str]] = []
    existing: list[dict[str, str]] = []

    for key, en in english.items():
        zh = chinese.get(key)
        if zh is None:
            missing.append({"key": key, "en": en})
        else:
            existing.append({"key": key, "en": en, "zh": zh})

    missing_characters = sum(len(item["en"]) for item in missing)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    write_json(MISSING_OUTPUT, missing)
    write_json(EXISTING_OUTPUT, existing)

    print(f"English translatable total: {len(english)}")
    print(f"Chinese existing: {len(existing)}")
    print(f"Missing: {len(missing)}")
    print(f"Missing English characters: {missing_characters}")


if __name__ == "__main__":
    main()
