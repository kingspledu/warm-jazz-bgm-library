import csv
import json
import re
import shutil
import struct
import subprocess
from pathlib import Path
from qa_audio_check import analyze_wav
import imageio_ffmpeg
from mutagen.mp3 import MP3

ROOT = Path(r"<PROJECT_ROOT>")
B1_MANIFEST = ROOT / "10_SCRIPTS" / "batch1_manifest.json"
B2_MANIFEST = ROOT / "10_SCRIPTS" / "batch2_manifest.json"
HQ_DIR = ROOT / "06_EXPORTS" / "HIGH_QUALITY"
MP3_DIRS = {
    "warm-jazz-bgm-audio-1": ROOT / "06_EXPORTS" / "WEB_MP3_192K",
    "warm-jazz-bgm-audio-2": ROOT / "06_EXPORTS" / "WEB_MP3_192K_VOL2",
    "warm-jazz-bgm-audio-3": ROOT / "06_EXPORTS" / "WEB_MP3_192K_VOL3",
}
WEB_CATALOG = ROOT / "09_WEB_APP" / "public" / "data" / "catalog.json"
REGISTER_CSV = ROOT / "00_PROJECT_ADMIN" / "TRACK_REGISTER.csv"
ASIDE_SESSIONS = Path(r"<ASIDE_SESSIONS_DIR>")
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
GITHUB_OWNER = "kingspledu"


def transcode(wav: Path, mp3: Path):
    mp3.parent.mkdir(parents=True, exist_ok=True)
    if mp3.exists() and mp3.stat().st_mtime >= wav.stat().st_mtime:
        return
    subprocess.run(
        [FFMPEG, "-y", "-i", str(wav), "-codec:a", "libmp3lame", "-b:a", "192k", "-ar", "44100", "-ac", "2", str(mp3)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )


def measure_lufs(mp3: Path) -> str:
    res = subprocess.run([FFMPEG, "-i", str(mp3), "-af", "ebur128=framelog=quiet", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="ignore")
    m = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", res.stderr)
    return f"{m[-1]} LUFS" if m else "Unknown"


def compute_peaks(mp3: Path, bars: int = 120) -> list[float]:
    res = subprocess.run([FFMPEG, "-i", str(mp3), "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                         check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    raw = res.stdout
    tot = len(raw) // 2
    if tot == 0:
        return [0.1] * bars
    s = struct.unpack(f"<{tot}h", raw)
    ch = max(1, tot // bars)
    pk = [round(max(abs(x) for x in s[i * ch:min(tot, (i + 1) * ch)]) / 32768.0, 3) for i in range(bars)]
    mx = max(pk) or 1.0
    return [round(max(0.06, p / mx), 3) for p in pk]


def main():
    b2 = json.loads(B2_MANIFEST.read_text(encoding="utf-8"))
    b2_map = {t["id"]: t for t in b2}

    # 1. Ingest new Batch 2 WAVs from Aside sessions + Downloads with automated QA
    qa_rejected = []
    qa_passed_new = 0
    all_wavs = []
    for sd in [ASIDE_SESSIONS, Path(r"<DOWNLOADS_DIR>")]:
        if sd.exists():
            all_wavs.extend(sd.rglob("*.wav"))
    for wav in sorted(all_wavs, key=lambda p: p.stat().st_mtime):
        stem = wav.stem.split(" (")[0]
        if stem not in b2_map:
            continue
        dst = HQ_DIR / f"{stem}.wav"
        if dst.exists():
            continue
        qa = analyze_wav(wav)
        if qa["pass"]:
            shutil.copy2(wav, dst)
            qa_passed_new += 1
            print(f"[QA PASS] {stem} ({qa['duration_s']}s)")
        else:
            qa_rejected.append((stem, qa["flags"]))
            print(f"[QA REJECT] {stem}: {qa['flags']}")

    # 2. Load existing catalog to preserve all 300 Batch 1 tracks without recomputing their peaks!
    existing_cat = json.loads(WEB_CATALOG.read_text(encoding="utf-8"))
    b1_tracks = [t for t in existing_cat["tracks"] if not t["id"].startswith("B2_")]
    existing_b2_map = {t["id"]: t for t in existing_cat["tracks"] if t["id"].startswith("B2_")}

    b2_catalog = []
    remaining = []
    for item in b2:
        tid = item["id"]
        wav_path = HQ_DIR / f"{tid}.wav"
        if not wav_path.exists():
            remaining.append(tid)
            continue

        repo = item["audioRepo"]
        mp3_rel = item["mp3Path"]
        mp3_path = MP3_DIRS[repo] / mp3_rel
        transcode(wav_path, mp3_path)

        if tid in existing_b2_map and existing_b2_map[tid].get("audioRepo") == repo:
            entry = existing_b2_map[tid]
            entry["name"] = item["name"]
            entry["pairId"] = item["pairId"] or None
            b2_catalog.append(entry)
            continue

        dur = round(MP3(str(mp3_path)).info.length, 1)
        b2_catalog.append({
            "id": tid,
            "name": item["name"],
            "category": item["category"],
            "cueType": item["cueType"],
            "batch": "Batch 2",
            "version": "v03",
            "status": "APPROVED" if item.get("alreadyDone") else "USER_REVIEW",
            "flowProject": "Audio Drama - Jazz Universe B2",
            "flowSession": "High-Contrast v3.0 Independent Session",
            "flowUrl": "",
            "prompt": item["prompt"] or "Approved High-Contrast v3.0 Pilot",
            "referenceAudio": "v3.0 Lightweight Acoustic Jazz Instructions",
            "targetBpm": item["bpm"],
            "targetBpmLabel": f"{item['bpm']} BPM",
            "actualFeel": item["feel"],
            "key": item["key"],
            "instruments": [x.strip() for x in item["instruments"].split(";") if x.strip()],
            "durationSec": dur,
            "fileFormat": "WAV (Original) / MP3 192kbps (Web)",
            "lufs": measure_lufs(mp3_path),
            "audioRepo": repo,
            "mp3Path": mp3_rel,
            "audioUrl": f"https://{GITHUB_OWNER}.github.io/{repo}/{mp3_rel}",
            "localAudioUrl": f"./audio/{mp3_rel}",
            "qaScore": 94 if item.get("alreadyDone") else None,
            "qaIdentity": 29 if item.get("alreadyDone") else None,
            "qaDialogue": 14 if item.get("alreadyDone") else None,
            "userDecision": "Approved (High-Contrast v3.0)" if item.get("alreadyDone") else "QA Passed — Ready for Review",
            "revisionNotes": "Batch 2 High-Contrast v3.0",
            "createdDate": "2026-12-08",
            "pairId": item["pairId"] or None,
            "peaks": compute_peaks(mp3_path, 120),
        })

    # Place Batch 2 (newest high-contrast tracks) FIRST, followed by Batch 1 (300 tracks)!
    all_tracks = b2_catalog + b1_tracks
    WEB_CATALOG.write_text(json.dumps({
        "project": "The Warm Little Jazz Universe",
        "tagline": "One Band. One World. One Sound.",
        "targetScale": 1200,
        "generatedAt": "2026-12-08",
        "tracks": all_tracks,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"BATCH 2 SYNC: {len(b2_catalog)}/300 B2 tracks | TOTAL CATALOG: {len(all_tracks)}/1200 ({qa_passed_new} new, {len(qa_rejected)} QA rejected, {len(remaining)} B2 remaining).")
    if remaining:
        print("NEXT 12 B2:", json.dumps(remaining[:12]))


if __name__ == "__main__":
    main()
