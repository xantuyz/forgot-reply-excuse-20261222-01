#!/usr/bin/env python3
"""Emit one standalone excuse for forgetting to reply to a text."""

import os
import sys
from pathlib import Path

EXCUSE = (
    "I saved your text for a future me with better posture, "
    "since it felt too important to answer slouching."
)


def output_path() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        return Path(folder) / "entry.txt"
    return Path("/output/entry.txt")


def check_excuse(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("excuse must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("excuse must stay on one line")
    if not 1 <= len(cleaned) <= 200:
        raise ValueError("excuse must be between 1 and 200 characters")
    if cleaned.count(".") != 1 or not cleaned.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    return cleaned


def main() -> int:
    excuse = check_excuse(EXCUSE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(excuse + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != excuse + "\n":
        raise RuntimeError("read-back self-check failed")
    if check_excuse(written) != excuse:
        raise RuntimeError("written excuse failed validation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
