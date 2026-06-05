#!/usr/bin/env python3
"""Estimate voiceover runtime from a script file."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


ENGLISH_WPM = (130, 150)
CHINESE_CPM = (220, 260)


def format_minutes(minutes: float) -> str:
    total_seconds = round(minutes * 60)
    mins, seconds = divmod(total_seconds, 60)
    return f"{mins}:{seconds:02d}"


def count_english_words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)?", text))


def count_chinese_chars(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def estimate(count: int, rate_range: tuple[int, int]) -> tuple[float, float]:
    slow_rate, fast_rate = rate_range
    return count / fast_rate, count / slow_rate


def main() -> int:
    parser = argparse.ArgumentParser(description="Estimate script runtime.")
    parser.add_argument("script_file", type=Path)
    parser.add_argument("--language", choices=["english", "chinese"], default="english")
    args = parser.parse_args()

    text = args.script_file.read_text(encoding="utf-8")

    if args.language == "english":
        count = count_english_words(text)
        low, high = estimate(count, ENGLISH_WPM)
        unit = "words"
        rate = "130-150 words per minute"
    else:
        count = count_chinese_chars(text)
        low, high = estimate(count, CHINESE_CPM)
        unit = "Chinese characters"
        rate = "220-260 Chinese characters per minute"

    print(f"File: {args.script_file}")
    print(f"Language: {args.language}")
    print(f"Count: {count} {unit}")
    print(f"Assumption: {rate}")
    print(f"Estimated runtime: {format_minutes(low)} to {format_minutes(high)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

