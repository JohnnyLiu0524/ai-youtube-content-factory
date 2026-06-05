# AI YouTube Content Factory

This project is a local production system for making high-quality, AI-assisted YouTube videos as a solo creator. It is designed for a technology and business analysis channel with documentary pacing, evidence-based claims, and a repeatable workflow.

It does not generate the final video automatically. It gives you the folders, templates, prompts, checklists, starter files, and helper scripts needed to move one video through a controlled production pipeline.

## Channel Positioning

- 70% technology and business analysis
- 20% macroeconomics and market structure
- 10% historical business and technology stories

Target inspiration: ColdFusion, MagnatesMedia, Veritasium, and Johnny Harris.

The quality bar is analytical, clear, well-paced, and source-aware. Avoid empty hype, political ranting, and unsupported claims.

## Folder Map

- `topics/`: candidate topic lists and scoring notes
- `research/`: reusable research notes
- `scripts/`: reusable script drafts
- `storyboards/`: reusable storyboard drafts
- `assets/`: shared media and source assets
- `prompts/`: AI prompts for each production stage
- `templates/`: reusable markdown and CSV templates
- `checklists/`: stage gates before moving forward, including a consolidated quality gate checklist
- `output/`: one folder per video project
- `tools/`: helper scripts
- `docs/`: workflow guidance, copyright notes, and quality standards

## Pipeline

1. Topic
2. Research
3. Script
4. Critique
5. Storyboard
6. Asset Plan
7. Voiceover
8. Editing Plan
9. Metadata
10. Publish Checklist
11. Retrospective

Think of each stage like an ETL/Data QE checkpoint. A video should not move downstream until the required fields, evidence, and quality checks are complete.

## How To Use AI Tools

- Topic: generate candidate ideas, then score them manually.
- Research: ask AI to produce structured notes, but verify major claims with primary or credible sources.
- Fact check: ask AI to challenge the claims and identify weak evidence.
- Script: use AI to turn verified research into a narrative draft.
- Critique: use AI as a harsh editor for pacing, retention, logic, and unsupported claims.
- Storyboard: use AI to break the script into shots and visual beats.
- Assets: use AI to generate image/video prompts only when real, lower-risk assets are not better.
- Metadata: use AI to generate title, thumbnail, description, tags, chapters, and pinned comment options.
- Retrospective: use AI to summarize performance data and propose experiments.

## Human Review Required

You must manually review:

- Every major factual claim
- Source credibility
- Copyright and license status
- Fair use or fair dealing assumptions
- Script tone and political neutrality
- Thumbnail/title promise versus actual content
- Final audio quality
- Final edit pacing
- Final YouTube upload settings

This system can make the process faster, but it should not be treated as an authority on facts, law, licensing, or platform performance.

## First Video From Start To Finish

The first video is planned in `FIRST_VIDEO_PLAN.md` and initialized under `output/spacex-vs-traditional-aerospace/`.

1. Read `FIRST_VIDEO_PLAN.md`.
2. Fill `output/spacex-vs-traditional-aerospace/research/research_brief.md` with verified sources.
3. Run the fact-check prompt against the research brief.
4. Expand `output/spacex-vs-traditional-aerospace/script/script_draft.md` into a full 8-minute script.
5. Estimate runtime:

```bash
python3 tools/estimate_runtime.py output/spacex-vs-traditional-aerospace/script/script_draft.md --language english
```

6. Critique and revise the script.
7. Check `checklists/quality_gate_checklist.md` before moving into storyboard and assets.
8. Complete the storyboard and generate an asset tracker:

```bash
python3 tools/storyboard_to_asset_tracker.py output/spacex-vs-traditional-aerospace/storyboard/storyboard.md -o output/spacex-vs-traditional-aerospace/assets/asset_tracker.csv
```

9. Record or generate voiceover.
10. Edit in CapCut, DaVinci Resolve, or similar.
11. Complete metadata and publishing checklist.
12. Publish, then complete a retrospective after 24 hours and 7 days.

## Helper Scripts

Create a new video project:

```bash
python3 tools/create_video_project.py my-video-slug
```

Estimate runtime:

```bash
python3 tools/estimate_runtime.py path/to/script.md --language english
python3 tools/estimate_runtime.py path/to/script.md --language chinese
```

Generate an asset tracker from a storyboard:

```bash
python3 tools/storyboard_to_asset_tracker.py path/to/storyboard.md -o path/to/asset_tracker.csv
```
