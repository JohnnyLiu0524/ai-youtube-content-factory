# Blocker Asset Resolution Plan

Inputs:

- `output/spacex-vs-traditional-aerospace/assets/priority_asset_collection_checklist.md`
- `output/spacex-vs-traditional-aerospace/assets/source_collection_plan.md`
- `output/spacex-vs-traditional-aerospace/assets/asset_tracker_v2.csv`

Scope:

- Shot 4: Falcon 9 booster landing
- Shot 39: 2015 Falcon 9 landing milestone
- Shot 47: verified Falcon 9 launch cadence chart

## Shot 4: Falcon 9 Booster Landing

### Why This Can Block Editing

This is the first hero visual and the hook payoff. If the landing visual is weak, unclear, or legally risky, the opening loses impact. It also appears before the thesis, so the viewer's first impression depends on this asset.

### Primary Asset Option

Use official SpaceX landing media only if usage terms clearly allow the intended YouTube use.

Search queries:

- `Falcon 9 first booster landing official SpaceX`
- `SpaceX Falcon 9 landing official video media`
- `SpaceX Falcon 9 first stage landing official photos`

Save target:

- `output/spacex-vs-traditional-aerospace/assets/collected/spacex/shot_004_spacex_falcon9_landing.ext`

### Backup Asset Option

Use NASA or public-domain launch/rocket imagery for the setup, then cut to a simple self-made landing diagram instead of official SpaceX footage.

Search queries:

- NASA Image and Video Library: `Falcon 9 landing NASA`
- NASA Image and Video Library: `commercial crew Falcon 9 launch`
- Wikimedia Commons: `Falcon 9 landing reusable rocket`

### Self-Made Fallback Option

Create a clean 2D or simple 3D animation:

- Dark background
- White/gray booster silhouette
- Descent line
- Landing burn glow
- Landing legs deploy
- Upright touchdown on pad or droneship-like generic platform
- No SpaceX logo, no mission patch, no copied broadcast frame

Prompt if using AI/video generation:

`Minimal documentary-style technical animation of a reusable orbital rocket booster descending vertically, engine plume slowing descent, landing legs deployed, upright landing on a generic pad, realistic but not branded, no logos, no readable text, 16:9.`

Save target:

- `output/spacex-vs-traditional-aerospace/assets/collected/fallback/shot_004_self_made_booster_landing_animation.ext`

### Data Needed

- Exact landing event used in the narration.
- Whether the shot is meant to represent the first successful Falcon 9 landing after orbital launch or a generic Falcon 9 landing.
- Source note for any official media used.

### Copyright Risk

- Official SpaceX media: medium until terms are checked.
- NASA/public-domain media: low if source terms confirm use.
- Self-made animation: low.

### Decision Rule

Use official SpaceX media only if terms are clear and source notes are saved. If terms are unclear after one focused collection pass, use the self-made animation. Do not use random YouTube reuploads or news clips.

### Final Recommended Approach

Use a self-made technical landing animation for safety, unless official SpaceX terms are clearly acceptable. The animation is sufficient for the hook because the narration is about the concept, not a frame-perfect replay.

## Shot 39: 2015 Falcon 9 Landing Milestone

### Why This Can Block Editing

This shot is the proof moment for reusability becoming visible. It must be factually precise and visually credible. It may block editing if the production depends on official SpaceX footage whose commercial-use status is unclear.

### Primary Asset Option

Use official SpaceX media from the December 2015 Falcon 9 landing only if usage terms are clear.

Search queries:

- `SpaceX Falcon 9 first landing December 2015 official`
- `Falcon 9 first stage landing December 21 2015 SpaceX official`
- `SpaceX ORBCOMM OG2 first landing official`

Save target:

- `output/spacex-vs-traditional-aerospace/assets/collected/spacex/shot_039_spacex_2015_landing.ext`

### Backup Asset Option

Use a self-made milestone card plus a technical animation:

- Text: `December 2015: Falcon 9 first-stage landing after orbital launch`
- Small booster landing icon
- Source label area for verified source
- No SpaceX logo unless usage is confirmed

Search queries for source verification:

- `NASA APOD Falcon 9 first stage landing December 2015`
- `Falcon 9 first successful first stage landing orbital launch December 2015`
- `ORBCOMM OG2 Falcon 9 landing December 2015 official`

### Self-Made Fallback Option

Create a short technical animation or static milestone card:

- 2015 date label
- Launch arc
- Stage separation
- Return arrow
- Upright landing icon
- Source footnote placeholder

Prompt if using AI/video generation:

`Clean documentary technical visualization of a reusable rocket first stage returning after orbital launch, shown as simplified trajectory lines and booster silhouette, milestone-card style, no logos, no readable fake text, 16:9.`

Save targets:

- `output/spacex-vs-traditional-aerospace/assets/collected/fallback/shot_039_2015_landing_milestone_card.png`
- `output/spacex-vs-traditional-aerospace/assets/collected/fallback/shot_039_self_made_landing_animation.ext`

### Data Needed

- Exact date: December 21/22, 2015 depending on local/UTC reference.
- Mission name.
- Whether the wording should be "after an orbital launch" or "after launching payloads to orbit."
- Source URL from SpaceX, NASA, or reputable reporting.

### Copyright Risk

- Official SpaceX media: medium until terms are checked.
- NASA APOD/source page for fact support: low for sourcing, but do not assume it provides all video rights.
- Self-made milestone card/animation: low.

### Decision Rule

Use official SpaceX footage only if terms are clear. If not, use a self-made milestone card plus technical animation. The fact must still be verified from a credible source even if the visual is self-made.

### Final Recommended Approach

Use a self-made milestone card and short technical animation, backed by verified NASA/SpaceX/reputable sources. This avoids rights dependency while preserving the proof moment.

## Shot 47: Verified Falcon 9 Launch Cadence Chart

### Why This Can Block Editing

This is the main data visual supporting the cadence flywheel. If the data is incomplete, stale, or inconsistently defined, the chart can undermine credibility. It is also date-sensitive because launch counts change throughout the year.

### Primary Asset Option

Build a self-made chart using verified launch count data by year.

Search queries:

- `Falcon 9 launches by year 2010 2026 data`
- `CSIS Aerospace Security Falcon 9 launch history`
- `SpaceX Falcon 9 launch history by year`
- `FAA commercial space launch data Falcon 9 launches by year`

Save target:

- `output/spacex-vs-traditional-aerospace/assets/collected/charts/shot_047_chart_falcon9_launch_cadence.png`

### Backup Asset Option

If current-year data is unclear, chart only completed years. For example:

- 2010 through last completed calendar year.
- Add a note: `Current year excluded because launch counts are still changing.`

### Self-Made Fallback Option

Use a simpler qualitative cadence graphic:

- Early years: few launches
- Reuse era: more launches
- Starlink era: high cadence
- No precise annual counts

This fallback should be used only if exact data cannot be reconciled quickly.

### Exact Data Fields Needed

Create a small source data file before rendering the chart:

- `year`
- `falcon_9_launches`
- `falcon_heavy_launches` if included
- `total_falcon_family_launches` if combining Falcon 9 and Falcon Heavy
- `reused_booster_flights` if used
- `data_scope` such as `Falcon 9 only` or `Falcon 9 + Falcon Heavy`
- `source_name`
- `source_url`
- `date_checked`
- `notes`

Recommended save target for source data:

- `output/spacex-vs-traditional-aerospace/assets/collected/charts/shot_047_falcon9_launch_cadence_source_data.csv`

### Where Data Should Be Verified

Prefer at least two of:

- CSIS Aerospace Security launch history.
- SpaceX official launch pages or mission list.
- FAA commercial space transportation data.
- Reputable spaceflight databases or reporting, only if definitions are clear.

Avoid:

- Unattributed social media charts.
- Wikipedia-only sourcing without cross-checking.
- Current-year counts that are not date-stamped.

### Copyright Risk

- Self-made chart: low.
- Data facts: low if sourced and cited.
- Copying another outlet's chart design: avoid; make original chart.

### Decision Rule

Use the precise annual chart only if the year counts can be reconciled and date-stamped. If counts conflict, either use completed years only or use the qualitative cadence graphic. Do not show exact current-year counts without a `date_checked` note.

### Final Recommended Approach

Build a self-made annual cadence chart using verified data through the last completed calendar year, then optionally add a small current-year annotation if checked close to publish. This is safer than relying on a third-party chart image.

## Editing Dependency Summary

- Shot 4 can be edited with a temporary placeholder animation immediately; final media rights can be resolved later.
- Shot 39 can be edited with a self-made milestone card immediately; final official footage is optional.
- Shot 47 should be resolved before final edit lock because the chart supports the cadence argument. A placeholder chart can be used during rough cut, but final data must be verified before publishing.

