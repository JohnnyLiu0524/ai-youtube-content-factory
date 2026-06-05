#!/usr/bin/env python3
"""Create a structured output folder for one video project."""

from __future__ import annotations

import argparse
from pathlib import Path


SUBFOLDERS = ["research", "script", "storyboard", "assets", "audio", "edit", "publish"]

STARTER_FILES = {
    "research/research_brief.md": "# Research Brief\n\n- Topic:\n- Core thesis:\n- Claims needing verification:\n- Sources to check:\n",
    "script/script_draft.md": "# Script Draft\n\n## Hook\n\n## Context\n\n## Conflict\n\n## Breakdown\n\n## Turning Point\n\n## Conclusion\n",
    "storyboard/storyboard.md": "# Storyboard\n\n| Shot number | Timestamp | Voiceover | Visual description | Asset type | Asset source | AI prompt | Editing note | Copyright risk |\n|---|---|---|---|---|---|---|---|---|\n",
    "assets/asset_tracker.csv": "shot_id,asset_name,asset_type,source,license_status,file_path,usage_note,copyright_risk,done\n",
    "publish/metadata.md": "# Publish Metadata\n\n- Final title:\n- Alternate titles:\n- Thumbnail text:\n- Description:\n- Tags:\n- Chapters:\n- Pinned comment:\n",
    "publish/checklist.md": "# Publish Checklist\n\n- [ ] Final script checked\n- [ ] Assets checked\n- [ ] Metadata complete\n- [ ] Final upload reviewed\n",
}


def valid_slug(value: str) -> str:
    allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-_")
    slug = value.strip()
    if not slug or any(char not in allowed for char in slug):
        raise argparse.ArgumentTypeError(
            "Slug must use only lowercase letters, numbers, hyphens, and underscores."
        )
    return slug


def create_project(slug: str) -> Path:
    root = Path("output") / slug
    root.mkdir(parents=True, exist_ok=True)

    for folder in SUBFOLDERS:
        (root / folder).mkdir(exist_ok=True)

    for relative_path, content in STARTER_FILES.items():
        target = root / relative_path
        if not target.exists():
            target.write_text(content, encoding="utf-8")

    return root


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a structured video project folder.")
    parser.add_argument("video_slug", type=valid_slug, help="Video slug, for example spacex-vs-traditional-aerospace")
    args = parser.parse_args()

    root = create_project(args.video_slug)
    print(f"Created or verified: {root}")
    for folder in SUBFOLDERS:
        print(f"- {root / folder}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
