# Decision Log — The Warm Little Jazz Universe

| Date | ID | Decision | Rationale | Approved By |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-08 | DEC-001 | Target library scale set to **1,200 approved tracks** across **4 batches × 300 tracks** | Fits user's multi-account workflow (user logs in manually per batch; extra accounts reserved as rejection/regeneration buffer) | User |
| 2026-12-08 | DEC-002 | **100% GitHub hosting** with 1 web repo (`warm-jazz-bgm-library`) + 3 audio repos (`warm-jazz-bgm-audio-1..3`) | Avoids external cloud accounts while staying safely under GitHub Pages 1GB limit (~580MB per audio repo at 192kbps MP3 × 400 tracks) | User |
| 2026-12-08 | DEC-003 | **192 kbps MP3** for web streaming & **individual MP3 downloads** (keep originals locally) | Preserves acoustic jazz piano & brushed drum high-frequency warmth while ensuring universal browser compatibility | User |
| 2026-12-08 | DEC-004 | Website UI is **English-first**, with **full production transparency** (prompts, QA scores, version history) and **all 4 specialized features** (A/B Full↔Underscore toggle, Voiceover Ducking Simulator, Cue Sheet Builder, Local-only QA Review Mode) | Maximizes utility as both an audio drama production tool and an open AI-music reference archive | User |
| 2026-12-08 | DEC-005 | **Early Website Launch at Stage 1** (starting with Main Theme candidates & Master Reference) | Lets user audition/compare Main Theme candidates in the live web UI and validates the GitHub pipeline from Track #1 | User |
