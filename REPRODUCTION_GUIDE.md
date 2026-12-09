# 🛠️ Complete Reproduction Guide — The Warm Little Jazz Universe (1,200 Tracks)

This guide documents the exact end-to-end pipeline used to produce, QA-verify, transcode, and publish all **1,200 tracks** of *The Warm Little Jazz Universe* using **Google Flow Music (Lyria 3.5)** and **100% GitHub Pages**.

---

## 1. Prerequisites

- **Node.js 18+** (for the React + Vite + TypeScript web app)
- **Python 3.10+** with audio tooling:
  ```bash
  pip install -r production-archive/10_SCRIPTS/requirements.txt
  # Installs: imageio-ffmpeg, mutagen
  ```
- **Git & GitHub CLI (`gh`)** authenticated to your GitHub account
- **Google Flow Music** (`https://www.flowmusic.app/`) account(s)

---

## 2. Core Production Rules (Lessons Learned)

Three critical quality rules were discovered during production and baked into the scripts:

1. **Zero Speech-Trigger Words (`sanitize_check()`):**
   Never include `dialogue`, `spoken`, `narration`, `narrator`, `voice`, `audio drama`, `story`, `lyrics`, `vocal`, `singing`, or `speech` in prompts or Producer Instructions — these cause Lyria 3.5 to hallucinate spoken words inside instrumental tracks. Every manifest generator enforces `sanitize_check()` programmatically.
2. **Independent Fresh Session Per Track:**
   Generating multiple tracks in one long chat session causes previous track outros to bleed into new track intros (**False-Ending Intro**). Always open a brand-new session for every track and include:
   > *"Structure: start cleanly on beat 1 with steady continuous musical energy and zero silent pauses in the first 10 seconds. Never begin with an ending cadence, fade-out, or silence gap. Pure acoustic instrumental music only."*
3. **High-Contrast Style Palette (v3.0+ Lightweight Producer Instructions):**
   Repeating identical `4/4 major 6/9 cool jazz` phrasing produces monotonous tracks. Use lightweight Producer Instructions (pure acoustic piano, upright bass, brushed/stick jazz drums, optional vibraphone) and cycle across **9 contrasting styles** (`3/4 Waltz`, `Bossa Nova`, `Solo Minor Piano`, `Piano-Bass Duo`, `Dorian Vibraphone`, `Stride/Shuffle`, `Slow 6/8 Blues`, `Upbeat Swing`, `Velvet Brush Ballad`).

---

## 3. Step-by-Step Pipeline

### Step A — Generate & Validate Track Manifests (300 tracks/batch)

All 4 batches (1,200 sanitized prompts) are already saved in `production-archive/10_SCRIPTS/batch1..4_manifest.json`. To regenerate or customize them:

```bash
python production-archive/10_SCRIPTS/generate_batch1_manifest.py
python production-archive/10_SCRIPTS/generate_batch2_manifest.py
python production-archive/10_SCRIPTS/generate_batch3_manifest.py
python production-archive/10_SCRIPTS/generate_batch4_manifest.py
```

Each script outputs 300 tracks split into:
- `MAIN`: 6 theme variations
- `CUE-01` ~ `CUE-10`: 10 scene categories × 25 tracks (12 Full + Underscore pairs + 1 Signature Bonus) = 250 tracks
- `CHAR`: 6 character archetypes × 4 variants = 24 tracks
- `TRNS`: 20 transitions & stingers

### Step B — Generate Tracks in Google Flow Music

1. Create a Flow Music project and paste the v3.0 Lightweight Producer Instructions from [`production-archive/01_MUSIC_BIBLE/FLOW_MUSIC_PRODUCER_INSTRUCTIONS.md`](./production-archive/01_MUSIC_BIBLE/FLOW_MUSIC_PRODUCER_INSTRUCTIONS.md).
2. For each track in `batchN_manifest.json`, start a **brand-new independent session**, submit:
   ```text
   Create a track titled "<TRACK_ID>".
   <PROMPT>
   ```
3. Download each finished track as **WAV** (`<TRACK_ID>.wav`).  
   *(Tip: Submit in 6–8 track batches, then download from `/library/my-songs`. Each track costs ~4–5 credits; Flow Music enforces a rolling burst limit around ~120–140 rapid tracks per account.)*

### Step C — Automated QA, 192 kbps MP3 Transcoding, LUFS & Waveforms

Run the automated QA & sync script for each batch (adjusting `ROOT` and input folders at the top of the script):

```bash
python production-archive/10_SCRIPTS/sync_batch2.py
python production-archive/10_SCRIPTS/sync_batch3.py
python production-archive/10_SCRIPTS/sync_batch4.py
```

What each sync script does automatically:
1. Scans downloaded WAVs and runs `qa_audio_check.py` (`analyze_wav`):
   - Rejects any track with `FALSE_ENDING_INTRO` (abrupt silence/restart dip in the first 10 seconds) or `CLIPPING`.
   - Lists any rejected/missing track IDs so you can regenerate only those tracks until `300/300` pass.
2. Transcodes passing WAVs via FFmpeg (`libmp3lame`, `192k`, `44.1 kHz`, stereo) into split 150-track volume folders (`WEB_MP3_192K_VOL2`..`VOL7`).
3. Measures integrated loudness (`LUFS` via `ebur128`) and computes 120-bar normalized waveform peak arrays.
4. Merges metadata into `public/data/catalog.json` without recomputing prior batches.

### Step D — Deploy 100% on GitHub Pages

1. Create public GitHub repositories for each 150-track audio volume (`warm-jazz-bgm-audio-1` through `warm-jazz-bgm-audio-7`), add `.nojekyll`, push the MP3s, and enable GitHub Pages on `main` (`/`).
2. Push this web app repository (`warm-jazz-bgm-library`). The included GitHub Actions workflow (`.github/workflows/deploy.yml`) automatically builds Vite and deploys to GitHub Pages!

---

## 4. Handling Listener Remake Requests

Listeners can flag any track directly from the web player using the **`Remake`** button:
- Collected requests can be submitted to GitHub Issues (`remake-request` label) or exported as `remake_queue.json`.
- To regenerate flagged tracks later, pull the Track IDs from `remake_queue.json` (or `gh issue list --label remake-request`), re-submit those prompts in fresh Flow Music sessions, re-run `sync_batchN.py`, and push the updated MP3 + `catalog.json`.
