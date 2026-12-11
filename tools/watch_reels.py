#!/usr/bin/env python3
"""Watch saved Instagram reels locally: video, frames, spoken words and on-screen text.

Usage:  python3 -I tools/watch_reels.py download    (fetch videos, no sign-in, no cookies)
        python3 -I tools/watch_reels.py process     (transcribe, take frames, read screen text)
        python3 -I tools/watch_reels.py now CODE... (do these ones first)

Input:  data/self_reel_codes.txt   lines of "CODE r|p DATE sent_to"
Output: .tmp/reels/<CODE>/  (disposable). Both commands can be rerun; finished reels are skipped.
Needs:  yt-dlp, ffmpeg, whisper-cli, a whisper model, and .tmp/bin/ocr (see tools/ocr.swift).
Videos are untrusted data: they are only decoded, never executed.
"""
import json
import random
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / ".tmp" / "reels"
CODES = ROOT / "data" / "self_reel_codes.txt"
HOME = Path.home()
YTDLP = HOME / "bin" / "yt-dlp"
FFMPEG = shutil.which("ffmpeg") or str(HOME / ".npm-global/bin/ffmpeg")
FFPROBE = shutil.which("ffprobe") or str(HOME / ".npm-global/bin/ffprobe")
WHISPER = shutil.which("whisper-cli") or str(HOME / ".npm-global/bin/whisper-cli")
MODEL = HOME / "hyperframes-tools/whisper.cpp/models/ggml-large-v3-turbo-q5_0.bin"
OCR = ROOT / ".tmp" / "bin" / "ocr"
DONE_FLAG = OUT / "_download_done"
BLOCKED = re.compile(r"rate.?limit|login required|HTTP Error 429|Please wait a few minutes", re.I)


def run(args, timeout=600):
    return subprocess.run([str(a) for a in args], capture_output=True, text=True,
                          errors="replace", timeout=timeout)


def codes():
    for line in CODES.read_text().splitlines():
        parts = line.split()
        if len(parts) >= 4 and re.fullmatch(r"[\w-]{5,}", parts[0]):
            yield parts[0], parts[1], parts[2], parts[3]


def load(path, default=None):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


def download(only=None):
    if not only:
        DONE_FLAG.unlink(missing_ok=True)
    todo = [c for c in codes() if not only or c[0] in only]
    blocked_in_row = 0
    pauses = 0
    for n, (code, kind, _, _) in enumerate(todo, 1):
        folder = OUT / code
        status = load(folder / "download.json", {})
        if status.get("status") in ("ok", "no_video"):
            continue
        folder.mkdir(parents=True, exist_ok=True)
        url = f"https://www.instagram.com/{'p' if kind == 'p' else 'reel'}/{code}/"
        try:
            r = run([YTDLP, "--ignore-config", "--no-exec", "--no-progress", "--ffmpeg-location",
                     Path(FFMPEG).parent, "-S", "res:720", "--merge-output-format", "mp4",
                     "--write-info-json", "--max-filesize", "250M", "--socket-timeout", "30",
                     "--playlist-end", "8", "-o", str(folder / "v_%(autonumber)02d.%(ext)s"), url])
            err = r.stderr
        except subprocess.TimeoutExpired:
            err = "timeout"
        videos = sorted(p.name for p in folder.glob("v_*.mp4"))
        if videos:
            state, blocked_in_row = "ok", 0
        elif "no video" in err.lower():
            state, blocked_in_row = "no_video", 0
        elif BLOCKED.search(err):
            state = "blocked"
            blocked_in_row += 1
        else:
            state = "failed"
        errors = [line for line in err.splitlines() if line.startswith("ERROR")]
        (folder / "download.json").write_text(json.dumps(
            {"status": state, "videos": videos, "error": (errors or [err[-300:] if not videos else ""])[-1]}))
        print(f"{n}/{len(todo)} {code} {state}", flush=True)
        if blocked_in_row >= 6:
            pauses += 1
            if pauses > 3:
                print("Instagram keeps refusing; stopping. Rerun later.", flush=True)
                break
            print("Instagram is refusing requests; pausing 10 minutes.", flush=True)
            time.sleep(600)
            blocked_in_row = 0
        time.sleep(random.uniform(2.5, 5.5))
    if not only:
        DONE_FLAG.write_text("done")


def probe(video):
    r = run([FFPROBE, "-v", "error", "-show_entries", "format=duration:stream=codec_type",
             "-of", "json", video])
    data = json.loads(r.stdout or "{}")
    duration = float(data.get("format", {}).get("duration", 0) or 0)
    audio = any(s.get("codec_type") == "audio" for s in data.get("streams", []))
    return duration, audio


def sheet(frames, work, name):
    pick = work / "pick"
    shutil.rmtree(pick, ignore_errors=True)
    pick.mkdir()
    count = min(12, len(frames))
    for i in range(count):
        src = frames[round(i * (len(frames) - 1) / max(count - 1, 1))]
        shutil.copy(src, pick / f"{i:02d}.jpg")
    rows = (count + 3) // 4
    run([FFMPEG, "-y", "-v", "error", "-framerate", "1", "-i", pick / "%02d.jpg", "-vf",
         f"scale=300:534:force_original_aspect_ratio=decrease,pad=300:534:(ow-iw)/2:(oh-ih)/2,tile=4x{rows}:padding=4",
         "-frames:v", "1", "-q:v", "4", name])
    shutil.rmtree(pick, ignore_errors=True)


def watch_video(video, work):
    duration, has_audio = probe(video)
    result = {"file": video.name, "duration": round(duration, 1), "language": "", "transcript": "",
              "screen_text": []}
    if has_audio:
        wav = work / "audio.wav"
        run([FFMPEG, "-y", "-v", "error", "-i", video, "-vn", "-ac", "1", "-ar", "16000", wav])
        base = work / "speech"
        run([WHISPER, "-m", MODEL, "-f", wav, "-l", "auto", "-oj", "-of", base, "-np"], timeout=900)
        speech = load(Path(f"{base}.json"), {})
        result["language"] = speech.get("result", {}).get("language", "")
        result["transcript"] = " ".join(s.get("text", "").strip() for s in speech.get("transcription", []))
        wav.unlink(missing_ok=True)
    interval = max(1.2, duration / 70) if duration else 1.2
    run([FFMPEG, "-y", "-v", "error", "-i", video, "-vf", f"fps=1/{interval:.3f},scale=720:-2",
         "-q:v", "4", work / "f_%03d.jpg"])
    frames = sorted(work.glob("f_*.jpg"))
    if frames:
        r = run([OCR, *frames], timeout=900)
        seen = set()
        for line in r.stdout.splitlines():
            if line.startswith("### "):
                continue
            key = re.sub(r"\W+", "", line.lower())
            if len(key) < 3 or key in seen:
                continue
            seen.add(key)
            result["screen_text"].append(line.strip())
        sheet(frames, work, work / "sheet.jpg")
    return result


def process(only=None):
    if not MODEL.exists() or not OCR.exists():
        sys.exit("Missing whisper model or OCR binary.")
    while True:
        finished = DONE_FLAG.exists()
        worked = 0
        for code, kind, date, sent in [c for c in codes() if not only or c[0] in only]:
            folder = OUT / code
            status = load(folder / "download.json", {})
            if status.get("status") != "ok" or (folder / "watched.json").exists():
                continue
            parts = []
            try:
                for i, name in enumerate(status["videos"]):
                    work = folder / f"part{i + 1}"
                    work.mkdir(exist_ok=True)
                    parts.append(watch_video(folder / name, work))
            except (subprocess.TimeoutExpired, OSError, ValueError) as error:
                print(f"{code} process failed: {error}", flush=True)
                continue
            infos = sorted(folder.glob("*.info.json"))
            captions, author = [], ""
            for path in infos:
                info = load(path, {})
                text = info.get("description") or ""
                if text and text not in captions:
                    captions.append(text)
                author = author or info.get("channel") or info.get("uploader_id") or info.get("uploader") or ""
            (folder / "watched.json").write_text(json.dumps(
                {"code": code, "kind": kind, "date": date, "sent_to": sent, "author": author,
                 "caption": "\n".join(captions), "parts": parts}, ensure_ascii=False, indent=1))
            worked += 1
            print(f"{code} watched {sum(p['duration'] for p in parts):.0f}s", flush=True)
        if only or (finished and not worked):
            break
        if not worked:
            time.sleep(20)
    print("processing finished", flush=True)


def now(only):
    """Jump the queue for chosen codes while the full run keeps going."""
    download(set(only))
    process(set(only))


if __name__ == "__main__":
    if sys.argv[1:2] == ["now"]:
        now(sys.argv[2:])
        sys.exit()
    {"download": download, "process": process}.get(
        sys.argv[1] if len(sys.argv) > 1 else "", lambda: sys.exit(__doc__))()
