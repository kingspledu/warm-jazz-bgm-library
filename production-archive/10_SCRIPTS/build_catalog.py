import csv
import json
import os
import re
import struct
import subprocess
from pathlib import Path
import imageio_ffmpeg
from mutagen.mp3 import MP3

ROOT = Path(r"<PROJECT_ROOT>")
REGISTER_CSV = ROOT / "00_PROJECT_ADMIN" / "TRACK_REGISTER.csv"
HQ_DIR = ROOT / "06_EXPORTS" / "HIGH_QUALITY"
MP3_DIR = ROOT / "06_EXPORTS" / "WEB_MP3_192K"
WEB_PUBLIC_DATA = ROOT / "09_WEB_APP" / "public" / "data"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

GITHUB_OWNER = "kingspledu"
AUDIO_REPO_URLS = {
    "warm-jazz-bgm-audio-1": f"https://{GITHUB_OWNER}.github.io/warm-jazz-bgm-audio-1",
    "warm-jazz-bgm-audio-2": f"https://{GITHUB_OWNER}.github.io/warm-jazz-bgm-audio-2",
    "warm-jazz-bgm-audio-3": f"https://{GITHUB_OWNER}.github.io/warm-jazz-bgm-audio-3",
}


def transcode_to_mp3(wav_path: Path, mp3_path: Path):
    mp3_path.parent.mkdir(parents=True, exist_ok=True)
    if mp3_path.exists() and mp3_path.stat().st_mtime >= wav_path.stat().st_mtime:
        return
    cmd = [
        FFMPEG, "-y", "-i", str(wav_path),
        "-codec:a", "libmp3lame", "-b:a", "192k",
        "-ar", "44100", "-ac", "2",
        str(mp3_path),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def measure_lufs(audio_path: Path) -> str:
    cmd = [
        FFMPEG, "-i", str(audio_path),
        "-af", "ebur128=framelog=quiet",
        "-f", "null", "-",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    matches = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", res.stderr)
    if matches:
        return f"{matches[-1]} LUFS"
    return "Unknown"


def compute_waveform_peaks(audio_path: Path, num_bars: int = 120) -> list[float]:
    cmd = [
        FFMPEG, "-i", str(audio_path),
        "-ac", "1", "-ar", "8000", "-f", "s16le", "-",
    ]
    res = subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    raw = res.stdout
    total_samples = len(raw) // 2
    if total_samples == 0:
        return [0.1] * num_bars
    samples = struct.unpack(f"<{total_samples}h", raw)
    chunk = max(1, total_samples // num_bars)
    peaks = []
    for i in range(num_bars):
        start = i * chunk
        end = min(total_samples, start + chunk)
        if start >= end:
            peaks.append(0.05)
        else:
            m = max(abs(s) for s in samples[start:end]) / 32768.0
            peaks.append(round(m, 3))
    max_p = max(peaks) or 1.0
    return [round(max(0.06, p / max_p), 3) for p in peaks]


def main():
    WEB_PUBLIC_DATA.mkdir(parents=True, exist_ok=True)
    rows = []
    with open(REGISTER_CSV, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        for row in reader:
            rows.append(row)

    catalog = []
    updated_rows = []
    for row in rows:
        track_id = row["Track_ID"].strip()
        wav_name = row.get("Source_Filename", "").strip()
        if not wav_name:
            # Find matching file in HQ_DIR
            candidates = list(HQ_DIR.glob(f"{track_id}_*.wav"))
            wav_path = candidates[0] if candidates else None
        else:
            wav_path = HQ_DIR / wav_name

        mp3_rel = row["Web_MP3_Path"].strip()
        mp3_path = MP3_DIR / mp3_rel
        peaks = [0.2] * 120

        if wav_path and wav_path.exists():
            print(f"Processing {track_id}: {wav_path.name} -> {mp3_rel}")
            transcode_to_mp3(wav_path, mp3_path)
            audio = MP3(str(mp3_path))
            duration = round(audio.info.length, 1)
            row["Duration_Sec"] = str(duration)
            row["File_Format"] = "WAV (Original) / MP3 192kbps (Web)"
            lufs = measure_lufs(mp3_path)
            row["LUFS_Integrated"] = lufs
            peaks = compute_waveform_peaks(mp3_path, 120)
        else:
            print(f"WARNING: WAV not found for {track_id}")

        repo = row["Audio_Repo"].strip() or "warm-jazz-bgm-audio-1"
        base_url = AUDIO_REPO_URLS.get(repo, "")
        audio_url = f"{base_url}/{mp3_rel.replace(os.sep, '/')}"

        catalog.append({
            "id": track_id,
            "name": row["Track_Name"].strip(),
            "category": row["Category"].strip(),
            "cueType": row["Cue_Type"].strip(),
            "batch": row["Batch"].strip(),
            "version": row["Version"].strip(),
            "status": row["Status"].strip(),
            "flowProject": row["Flow_Project"].strip(),
            "flowSession": row["Flow_Session"].strip(),
            "flowUrl": f"https://www.flowmusic.app{row['Flow_Song_Link_ID'].strip()}" if row["Flow_Song_Link_ID"].strip().startswith("/") else row["Flow_Song_Link_ID"].strip(),
            "prompt": row["Prompt"].strip(),
            "referenceAudio": row["Reference_Audio"].strip(),
            "targetBpm": int(re.search(r"\d+", row["Target_BPM"]).group()) if re.search(r"\d+", row["Target_BPM"]) else 112,
            "targetBpmLabel": row["Target_BPM"].strip(),
            "actualFeel": row["Actual_Feel"].strip(),
            "key": row["Key_Tonal_Center"].strip(),
            "instruments": [i.strip() for i in row["Instruments"].split(";") if i.strip()],
            "durationSec": float(row["Duration_Sec"]) if row["Duration_Sec"] else 0.0,
            "fileFormat": row["File_Format"].strip(),
            "lufs": row["LUFS_Integrated"].strip(),
            "audioRepo": repo,
            "mp3Path": mp3_rel.replace(os.sep, "/"),
            "audioUrl": audio_url,
            "localAudioUrl": f"./audio/{mp3_rel.replace(os.sep, '/')}",
            "qaScore": int(row["QA_Score"]) if row["QA_Score"].isdigit() else None,
            "qaIdentity": int(row["QA_Identity_Score"]) if row["QA_Identity_Score"].isdigit() else None,
            "qaDialogue": int(row["QA_Dialogue_Score"]) if row["QA_Dialogue_Score"].isdigit() else None,
            "userDecision": row["User_Decision"].strip(),
            "revisionNotes": row["Revision_Notes"].strip(),
            "createdDate": row["Created_Date"].strip(),
            "pairId": row.get("Pair_ID", "").strip() or None,
            "peaks": peaks,
        })
        updated_rows.append(row)

    # Write updated CSV back
    with open(REGISTER_CSV, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(updated_rows)

    out_json = WEB_PUBLIC_DATA / "catalog.json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump({
            "project": "The Warm Little Jazz Universe",
            "tagline": "One Band. One World. One Sound.",
            "targetScale": 1200,
            "generatedAt": "2026-12-08",
            "tracks": catalog,
        }, f, ensure_ascii=False, indent=2)
    print(f"Wrote {len(catalog)} tracks to {out_json}")


if __name__ == "__main__":
    main()
