# The Warm Little Jazz Universe — Audio Drama BGM Library

**One Band. One World. One Sound.**

Original mid-century West Coast cool jazz acoustic piano trio background music library for an audio drama, produced with Google Flow Music and published as an open English-first web reference library on GitHub Pages.

## Project Goals
- **Sonic Identity:** Warm, playful, and bittersweet 1950s–60s West Coast cool jazz acoustic piano trio (Acoustic Piano + Upright Bass + Brushed Jazz Drums; optional subtle Vibraphone).
- **Target Scale:** **1,200 Approved Tracks** (4 batches × 300 tracks).
- **Web Publishing Architecture:** 100% GitHub-hosted static site (`warm-jazz-bgm-library`) + 3 audio repositories (`warm-jazz-bgm-audio-1` to `3`, 192kbps MP3, ~400 tracks each).
- **Open Reference Policy:** Full production metadata (Flow Music prompts, QA 100-point scores, version history) + individual 192kbps MP3 download buttons + A/B Full/Underscore player + Dialogue Ducking Simulator + Cue Sheet Builder.

## Directory Layout
- `00_PROJECT_ADMIN/` — Audits, status, decision log, changelog, `TRACK_REGISTER.csv`
- `01_MUSIC_BIBLE/` — Core musical identity, sonic rules, Flow Music Producer Instructions
- `02_MASTER_THEME/` — Master Theme prompts, candidates, approved master, reference audio
- `03_CHARACTER_MOTIFS/` — Character archetype & script-specific motifs
- `04_CUE_LIBRARY/` — 10 core scene categories + Transitions/Stingers
- `05_EPISODES/` — Episode scene cue maps & assigned cues
- `06_EXPORTS/` — High-quality originals, editing copies, final masters, 192kbps web MP3s
- `07_QA/` — QA scorecard, listening notes, rejected tracks archive
- `08_PROMPT_LIBRARY/` — Reusable master, scene cue, and revision prompts
- `09_WEB_APP/` — Vite + React + TypeScript English-first BGM reference website
- `10_SCRIPTS/` — Python/FFmpeg audio pipeline (transcoding, LUFS, waveform peaks, `catalog.json`)
