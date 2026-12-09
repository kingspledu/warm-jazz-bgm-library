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
B4_MANIFEST = ROOT / "10_SCRIPTS" / "batch4_manifest.json"
HQ_DIR = ROOT / "06_EXPORTS" / "HIGH_QUALITY"
MP3_DIRS = {
    "warm-jazz-bgm-audio-6": ROOT / "06_EXPORTS" / "WEB_MP3_192K_VOL6",
    "warm-jazz-bgm-audio-7": ROOT / "06_EXPORTS" / "WEB_MP3_192K_VOL7",
}
WEB_CATALOG = ROOT / "09_WEB_APP" / "public" / "data" / "catalog.json"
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
    b4 = json.loads(B4_MANIFEST.read_text(encoding="utf-8"))
    b4_map = {t["id"]: t for t in b4}

    qa_rejected = []
    qa_passed_new = 0
    all_wavs = []
    for sd in [ASIDE_SESSIONS, Path(r"<DOWNLOADS_DIR>")]:
        if sd.exists():
            all_wavs.extend(sd.rglob("*.wav"))
    for wav in sorted(all_wavs, key=lambda p: p.stat().st_mtime):
        stem = wav.stem.split(" (")[0]
        if stem not in b4_map:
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

    existing_cat = json.loads(WEB_CATALOG.read_text(encoding="utf-8"))
    prior_tracks = [t for t in existing_cat["tracks"] if not t["id"].startswith("B4_")]
    existing_b4_map = {t["id"]: t for t in existing_cat["tracks"] if t["id"].startswith("B4_")}

    b4_catalog = []
    remaining = []
    for item in b4:
        tid = item["id"]
        repo = item["audioRepo"]
        mp3_rel = item["mp3Path"]
        if tid in existing_b4_map and existing_b4_map[tid].get("audioRepo") == repo:
            entry = existing_b4_map[tid]
            entry["name"] = item["name"]
            entry["pairId"] = item["pairId"] or None
            b4_catalog.append(entry)
            continue

        wav_path = HQ_DIR / f"{tid}.wav"
        if not wav_path.exists():
            remaining.append(tid)
            continue

        mp3_path = MP3_DIRS[repo] / mp3_rel
        transcode(wav_path, mp3_path)

        dur = round(MP3(str(mp3_path)).info.length, 1)
        b4_catalog.append({
            "id": tid,
            "name": item["name"],
            "category": item["category"],
            "cueType": item["cueType"],
            "batch": "Batch 4",
            "version": "v04",
            "status": "USER_REVIEW",
            "flowProject": "Audio Drama - Jazz Universe B4",
            "flowSession": "High-Contrast v4.0 Finale Independent Session",
            "flowUrl": "",
            "prompt": item["prompt"],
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
            "qaScore": None,
            "qaIdentity": None,
            "qaDialogue": None,
            "userDecision": "QA Passed — Ready for Review",
            "revisionNotes": "Batch 4 High-Contrast v4.0 Finale",
            "createdDate": "2026-12-09",
            "pairId": item["pairId"] or None,
            "peaks": compute_peaks(mp3_path, 120),
        })

    all_tracks = b4_catalog + prior_tracks
    WEB_CATALOG.write_text(json.dumps({
        "project": "The Warm Little Jazz Universe",
        "tagline": "One Band. One World. One Sound.",
        "targetScale": 1200,
        "generatedAt": "2026-12-09",
        "tracks": all_tracks,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"BATCH 4 SYNC: {len(b4_catalog)}/300 B4 tracks | TOTAL CATALOG: {len(all_tracks)}/1200 ({qa_passed_new} new, {len(qa_rejected)} QA rejected, {len(remaining)} B4 remaining).")
    if remaining:
        print("NEXT 12 B4:", json.dumps(remaining[:12]))


if __name__ == "__main__":
    main()
