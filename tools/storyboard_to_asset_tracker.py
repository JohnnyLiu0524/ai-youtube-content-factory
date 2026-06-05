#!/usr/bin/env python3
"""Generate a starter asset tracker CSV from a markdown storyboard table."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


FIELDNAMES = [
    "shot_id",
    "asset_name",
    "asset_type",
    "source",
    "license_status",
    "file_path",
    "usage_note",
    "copyright_risk",
    "done",
]


def normalize_risk(value: str) -> str:
    lowered = value.strip().lower()
    if "high" in lowered:
        return "high"
    if "medium" in lowered:
        return "medium"
    if "low" in lowered:
        return "low"
    return lowered or "pending"


def split_markdown_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def parse_storyboard(path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    headers: list[str] | None = None

    for line in lines:
        stripped = line.strip()
        if not stripped.startswith("|") or "---" in stripped:
            continue

        cells = split_markdown_row(stripped)
        if not cells:
            continue

        first_cell = cells[0].lower()
        if first_cell in {"shot number", "shot"}:
            headers = [cell.lower() for cell in cells]
            continue

        if headers:
            row_by_header = {header: cells[index] if index < len(cells) else "" for index, header in enumerate(headers)}
            shot_id = row_by_header.get("shot number") or row_by_header.get("shot") or row_by_header.get("shot_id") or row_by_header.get("shot id")
            visual = row_by_header.get("visual description") or row_by_header.get("visual") or f"Shot {shot_id} asset"
            asset_type = row_by_header.get("asset type") or row_by_header.get("asset_type")
            source = row_by_header.get("asset source") or row_by_header.get("suggested asset source") or row_by_header.get("source")
            note = row_by_header.get("editing note") or row_by_header.get("usage note") or row_by_header.get("note")
            risk = row_by_header.get("copyright risk") or row_by_header.get("copyright_risk")
        elif len(cells) >= 9:
            shot_id, _timestamp, _voiceover, visual, asset_type, source, _prompt, note, risk = cells[:9]
        else:
            continue
        rows.append(
            {
                "shot_id": shot_id,
                "asset_name": visual or f"Shot {shot_id} asset",
                "asset_type": asset_type,
                "source": source,
                "license_status": "pending",
                "file_path": "",
                "usage_note": note,
                "copyright_risk": normalize_risk(risk),
                "done": "no",
            }
        )

    if not rows:
        rows.append(
            {
                "shot_id": "1",
                "asset_name": "Starter asset",
                "asset_type": "image/video/chart",
                "source": "pending",
                "license_status": "pending",
                "file_path": "",
                "usage_note": "Replace with storyboard-derived asset.",
                "copyright_risk": "pending",
                "done": "no",
            }
        )

    return rows


def write_csv(rows: list[dict[str, str]], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description="Create an asset tracker from a storyboard markdown table.")
    parser.add_argument("storyboard", type=Path)
    parser.add_argument("-o", "--output", type=Path, required=True)
    args = parser.parse_args()

    rows = parse_storyboard(args.storyboard)
    write_csv(rows, args.output)
    print(f"Wrote {len(rows)} asset rows to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
