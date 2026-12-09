import json
import math
import struct
import subprocess
import sys
from pathlib import Path
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


def analyze_wav(wav_path: Path) -> dict:
    """Analyze a WAV/MP3 for false-ending intros (early drop/silence followed by restart) and technical QA."""
    cmd = [FFMPEG, "-i", str(wav_path), "-ac", "1", "-ar", "8000", "-f", "s16le", "-"]
    res = subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    raw = res.stdout
    n = len(raw) // 2
    if n < 8000:
        return {"file": wav_path.name, "error": "Too short"}
    samples = struct.unpack(f"<{n}h", raw)

    # Compute RMS in 0.25-second windows
    win = 2000  # 0.25s at 8000Hz
    rms_db = []
    peak_max = 0
    for i in range(0, n - win, win):
        chunk = samples[i : i + win]
        p = max(abs(x) for x in chunk)
        if p > peak_max:
            peak_max = p
        sq = sum(x * x for x in chunk) / win
        rms = math.sqrt(sq) / 32768.0
        db = 20 * math.log10(rms) if rms > 1e-6 else -96.0
        rms_db.append(round(db, 1))

    duration_s = round(n / 8000.0, 1)
    # Check first 40 seconds (160 windows) for False-Ending Intro:
    # Pattern: active audio (> -35 dB) -> drops below -48 dB for >= 0.75s (3 windows) -> returns > -32 dB
    check_len = min(len(rms_db), 160)
    saw_initial_audio = False
    low_streak = 0
    low_start_t = None
    false_ending_events = []

    for idx in range(check_len):
        t = idx * 0.25
        db = rms_db[idx]
        if not saw_initial_audio:
            if db > -35.0:
                saw_initial_audio = True
        else:
            if db < -46.0:
                if low_streak == 0:
                    low_start_t = t
                low_streak += 1
            else:
                if low_streak >= 3 and db > -32.0:
                    false_ending_events.append({
                        "gap_start_s": round(low_start_t, 2),
                        "gap_end_s": round(t, 2),
                        "gap_dur_s": round(low_streak * 0.25, 2),
                    })
                low_streak = 0

    clipping = peak_max >= 32760
    flags = []
    if false_ending_events:
        flags.append(f"FALSE_ENDING_INTRO({len(false_ending_events)}x @ {false_ending_events[0]['gap_start_s']}s)")
    if clipping:
        flags.append("CLIPPING")

    return {
        "file": wav_path.name,
        "duration_s": duration_s,
        "false_ending_events": false_ending_events,
        "clipping": clipping,
        "flags": flags,
        "pass": len(flags) == 0,
    }


def main():
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        r"<PROJECT_ROOT>\06_EXPORTS\HIGH_QUALITY"
    )
    files = [target] if target.is_file() else sorted(target.glob("*.wav"))
    results = []
    for f in files:
        r = analyze_wav(f)
        results.append(r)
        status = "PASS" if r["pass"] else f"FLAG: {', '.join(r['flags'])}"
        print(f"{r['file']:48s} | {r['duration_s']:5.1f}s | {status}")
    flagged = [r for r in results if not r["pass"]]
    print(f"\nSummary: {len(results) - len(flagged)}/{len(results)} passed, {len(flagged)} flagged.")


if __name__ == "__main__":
    main()
