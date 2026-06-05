# Generate Scratch TTS Instructions

No local TTS generation tool is currently configured in this project. Use an external TTS tool for the scratch voiceover.

## Recommended Tool

Use ElevenLabs first if available. It usually gives better long-form narration control than built-in editor TTS.

Good alternatives:

- CapCut TTS for quick timing tests.
- DaVinci Resolve voice tools if available.
- Any TTS tool that can export WAV or high-quality MP3.

## Script To Use

For scratch timing, use:

`output/spacex-vs-traditional-aerospace/audio/tts_script_scratch_no_verify.md`

This version removes `[VERIFY]` markers only for scratch voiceover timing. The verification markers remain in:

`output/spacex-vs-traditional-aerospace/audio/tts_script_clean.md`

## How To Generate The Scratch Voiceover

1. Open `tts_script_scratch_no_verify.md`.
2. Copy the narration text.
3. Paste it into ElevenLabs, CapCut TTS, or another TTS tool.
4. Choose a calm documentary-style English voice.
5. Generate a full pass.
6. Export as WAV if possible. Use high-quality MP3 if WAV is unavailable.
7. Save the file to:

`output/spacex-vs-traditional-aerospace/audio/`

Use one of these filenames:

- `scratch_voiceover_v1.wav`
- `scratch_voiceover_v1.mp3`

## Recommended Voice Style

- Calm, analytical, documentary narration.
- Clear general-audience delivery.
- Curious but controlled.
- No hype, no trailer voice, no sarcasm.
- Avoid sounding like an ad for SpaceX.

## Recommended Pacing

- Target: 135-145 words per minute.
- Slightly slower during the opening and conclusion.
- Add short pauses after:
  - "But the landing was not the real disruption."
  - "It is a story about two operating models."
  - "Failure is not automatically useful."
  - "The real question was: can the hardware fly again?"
  - "So why did SpaceX beat traditional aerospace companies?"

## Export Settings

Preferred:

- WAV
- 44.1 kHz or 48 kHz
- Mono or stereo is acceptable for scratch

Acceptable:

- MP3
- 192 kbps or higher

Target filename:

- `scratch_voiceover_v1.wav`
- or `scratch_voiceover_v1.mp3`

Save location:

`output/spacex-vs-traditional-aerospace/audio/`

## After Export

1. Place the audio file in the audio folder.
2. Import it into the editor.
3. Build the rough cut against this scratch track.
4. Mark any lines that sound unnatural.
5. Do not use scratch voiceover for final publish until all `[VERIFY]` claims are resolved or removed.

