# 🎺 The Warm Little Jazz Universe — `v1.0 Master Edition`

> **One Band. One World. One Sound.**  
> An open **1,200-track (54.9-hour)** original mid-century West Coast cool jazz acoustic audio drama BGM library built with Google Flow Music (Lyria 3.5) and hosted 100% on GitHub Pages.

- **Live Reference Library:** https://kingspledu.github.io/warm-jazz-bgm-library/
- **Docs & Reproduction Portal (Web):** https://kingspledu.github.io/warm-jazz-bgm-library/docs.html
- **Step-by-Step Reproduction Guide:** [REPRODUCTION_GUIDE.md](./REPRODUCTION_GUIDE.md)
- **Full 1,200-Track Metadata CSV:** [production-archive/00_PROJECT_ADMIN/TRACK_REGISTER_1200.csv](./production-archive/00_PROJECT_ADMIN/TRACK_REGISTER_1200.csv)

---

## 📦 Architecture (100% GitHub Pages · 8 Repositories)

To stay safely under GitHub Pages' 1 GB per-repository soft limit, 192 kbps stereo MP3s (~5 MB/track) are split across 7 dedicated audio repositories (~150 tracks / ~750 MB each):

| Batch | Tracks | Style & Version | Repository |
| :--- | :---: | :--- | :--- |
| **Batch 1** | 300 | Clean v2.0 (Mid-Century Cool Jazz Trio) | [`warm-jazz-bgm-audio-1`](https://github.com/kingspledu/warm-jazz-bgm-audio-1) |
| **Batch 2** | 300 | High-Contrast v3.0 (9 Contrasting Acoustic Styles) | [`warm-jazz-bgm-audio-2`](https://github.com/kingspledu/warm-jazz-bgm-audio-2) (150) · [`warm-jazz-bgm-audio-3`](https://github.com/kingspledu/warm-jazz-bgm-audio-3) (150) |
| **Batch 3** | 300 | High-Contrast v3.1 (Seasonal & Mood Expansion) | [`warm-jazz-bgm-audio-4`](https://github.com/kingspledu/warm-jazz-bgm-audio-4) (150) · [`warm-jazz-bgm-audio-5`](https://github.com/kingspledu/warm-jazz-bgm-audio-5) (150) |
| **Batch 4** | 300 | High-Contrast v4.0 (Grand Finale) | [`warm-jazz-bgm-audio-6`](https://github.com/kingspledu/warm-jazz-bgm-audio-6) (150) · [`warm-jazz-bgm-audio-7`](https://github.com/kingspledu/warm-jazz-bgm-audio-7) (150) |
| **Web App + Archive** | **1,200** | **`v1.0 Master Edition`** | [`warm-jazz-bgm-library`](https://github.com/kingspledu/warm-jazz-bgm-library) (this repo) |

---

## 📂 Complete Production Archive (`production-archive/`)

Everything required to understand, audit, or reproduce the entire 1,200-track library is included in [`production-archive/`](./production-archive/):

- **[`00_PROJECT_ADMIN/`](./production-archive/00_PROJECT_ADMIN/)** — Master Spec, Deployment Plan, Decision Log, Environment Audit, Flow Music Capability Check, Changelog, Project Status, and `TRACK_REGISTER_1200.csv`.
- **[`01_MUSIC_BIBLE/`](./production-archive/01_MUSIC_BIBLE/)** — `MUSIC_BIBLE.md`, `SONIC_IDENTITY.md`, and `FLOW_MUSIC_PRODUCER_INSTRUCTIONS.md`.
- **[`02_MASTER_THEME/`](./production-archive/02_MASTER_THEME/)** — Approved Master Theme spec (`Quickstep Porch` / `MAIN_THEME_C_v01_APPROVED`) and candidate prompts.
- **[`07_QA/`](./production-archive/07_QA/)** — `QA_SCORECARD.md`, `LISTENING_NOTES.md`, and `REJECTED_TRACKS.md`.
- **[`08_PROMPT_LIBRARY/`](./production-archive/08_PROMPT_LIBRARY/)** — Reusable master theme, scene cue, and revision prompt templates.
- **[`10_SCRIPTS/`](./production-archive/10_SCRIPTS/)** — All 4 Python manifest generators (`generate_batch1..4_manifest.py`), all 4 sanitized 300-track JSON manifests (`batch1..4_manifest.json` — all 1,200 prompts), automated audio QA checker (`qa_audio_check.py`), MP3/LUFS/waveform transcoders (`build_catalog.py`, `sync_batch2..4.py`), and `requirements.txt`.

---

## 🎧 Web App Features

- Continuous playback, **Repeat (`All` / `1` / `Off`)**, **Shuffle**, and **Media Session API** background & lock-screen controls
- **40 × 30-Track Offline Packs** via PWA Cache Storage (`Offline Only` filter) + client-side Store-mode **`ZIP + M3U`** export
- **Full ↔ Underscore A/B Comparison**, **Voiceover Dialogue Ducking Simulator (`0 / -12 / -18 dB`)**, and **Episode Cue Sheet Builder (`SCENE_CUE_MAP.md`)**
- **Player `Remake` Request Button & Shared `Remake List`** (exports `remake_queue.json` or submits directly to GitHub Issues with label `remake-request` for batch regeneration)
- **Local QA Review Mode** (`?mode=qa`) with keyboard shortcuts (`Space`, `A`, `E`, `R`, `J/K`) and CSV export

---

## 🛠️ Local Web App Development

```bash
npm install
npm run dev      # local preview
npm run build    # production build -> dist/
```
