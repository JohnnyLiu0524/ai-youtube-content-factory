# Master Workflow

Use this operating procedure for every video.

Before advancing between major stages, use `checklists/quality_gate_checklist.md` as the consolidated gate review.

## 1. Topic

1. Generate 10-20 ideas using `prompts/topic_generation_prompt.md`.
2. Score each serious candidate with `templates/topic_scorecard.md`.
3. Pick one primary topic and two backups.
4. Confirm the topic has a clear conflict, stakes, visual potential, and enough credible sources.

Exit criteria:

- One clear thesis candidate
- Audience demand is plausible
- Copyright risk is manageable
- Research difficulty is realistic

## 2. Research

1. Create or copy a research brief from `templates/research_brief_template.md`.
2. Use `prompts/research_prompt.md` to gather structured notes.
3. Add sources manually from credible outlets, primary documents, official pages, books, filings, or reputable interviews.
4. Mark every claim that still needs verification.
5. Run `prompts/fact_check_prompt.md`.

Exit criteria:

- Core thesis is supported
- Major claims have source candidates
- Weakest part of the topic is identified
- No major claim is treated as final without verification

## 3. Script

1. Use `templates/script_template.md`.
2. Generate a first draft with `prompts/script_prompt.md`.
3. Keep the target runtime at 8 minutes for the first video.
4. Use `tools/estimate_runtime.py` to check pacing.
5. Revise for clarity and general-audience comprehension.

Exit criteria:

- Strong first 15 seconds
- One clear thesis
- New information every 20-30 seconds
- No unsupported major claims

## 4. Critique

1. Run `prompts/script_critique_prompt.md`.
2. Fix weak hook, weak logic, slow sections, unsupported claims, and confusing transitions.
3. Read the script out loud.
4. Cut anything that is clever but not useful.

Exit criteria:

- Hook creates a clear question
- Each section advances the story
- The conclusion pays off the opening

## 5. Storyboard

1. Use `templates/storyboard_template.md`.
2. Convert the script with `prompts/storyboard_prompt.md`.
3. Aim for visual changes every 3-6 seconds.
4. Identify sections where charts, maps, timelines, product shots, archival photos, or simple motion graphics are better than AI visuals.

Exit criteria:

- Every script beat has a planned visual
- Asset type and source are identified
- Copyright risk is visible before editing starts

## 6. Asset Plan

1. Generate AI visual prompts with `prompts/asset_prompt_generator.md`.
2. Create or update the asset tracker.
3. Prefer low-risk assets: original charts, public domain media, permissive licenses, official press kits with allowed use, and self-created graphics.
4. Avoid copyrighted music, broadcast footage, movie clips, TV footage, and unclear licenses.

Exit criteria:

- Every needed asset has an owner, source, license status, and file path
- High-risk assets are replaced or removed

## 7. Voiceover

1. Finalize the script before recording.
2. Use a clear, measured documentary delivery.
3. Record clean audio or generate voiceover with ElevenLabs or similar.
4. Listen through once without visuals.

Exit criteria:

- Audio is clean
- Pronunciation is checked
- Pace supports retention

## 8. Editing Plan

1. Build the rough cut against the voiceover.
2. Add visuals from the storyboard and asset tracker.
3. Use charts and motion graphics to explain business or technical ideas.
4. Remove long static screens.
5. Keep music low and legally safe.

Exit criteria:

- Visual change every 3-6 seconds
- No asset has unresolved copyright risk
- Audio mix is clear

## 9. Metadata

1. Use `templates/publish_metadata_template.md`.
2. Generate title and thumbnail options with `prompts/title_thumbnail_prompt.md`.
3. Make sure the title and thumbnail promise matches the video.
4. Add description, tags, chapters, and pinned comment.

Exit criteria:

- Title is specific and not misleading
- Thumbnail is readable at small size
- Description includes source notes where appropriate

## 10. Publish

1. Complete `checklists/publish_checklist.md`.
2. Rewatch the full upload draft.
3. Check title, thumbnail, description, chapters, end screen, cards, subtitles, and visibility.
4. Publish or schedule.

Exit criteria:

- Final video matches metadata
- No unresolved major claims
- No unresolved high-risk assets

## 11. Retrospective

1. After 24 hours and 7 days, copy `templates/retrospective_template.md`.
2. Fill in views, CTR, average view duration, retention drop-offs, and comments summary.
3. Run `prompts/post_publish_review_prompt.md`.
4. Pick one experiment for the next video.

Exit criteria:

- One lesson about topic/title/thumbnail
- One lesson about retention
- One concrete change for the next video
