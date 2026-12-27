#!/usr/bin/env python3
"""
Whisper word-level transcription & viral 9:16 ASS caption generator.
Uses faster-whisper (CPU INT8) + FFmpeg to produce:
  - transcript_words.json (for HyperFrames / motion-graphics sync)
  - captions.srt          (standard subtitles)
  - captions.ass          (bold TikTok/Shorts/Reels safe-zone captions with active-word highlight)
  - optional burned-in MP4 when --burn is passed
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from faster_whisper import WhisperModel


ASS_HEADER = """[Script Info]
Title: Viral Social Captions
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Viral,Arial Black,74,&H00FFFFFF,&H0000E5FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,3,2,80,140,420,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def fmt_srt_time(seconds: float) -> str:
    ms = max(0, int(round(seconds * 1000)))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def fmt_ass_time(seconds: float) -> str:
    cs = max(0, int(round(seconds * 100)))
    h, rem = divmod(cs, 360000)
    m, rem = divmod(rem, 6000)
    s, cs = divmod(rem, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def escape_ass(text: str) -> str:
    return text.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}").strip()


def build_chunks(words: list[dict], max_words: int = 3, max_gap: float = 0.45) -> list[list[dict]]:
    chunks: list[list[dict]] = []
    cur: list[dict] = []
    for w in words:
        if cur and (len(cur) >= max_words or (w["start"] - cur[-1]["end"]) > max_gap):
            chunks.append(cur)
            cur = []
        cur.append(w)
    if cur:
        chunks.append(cur)
    return chunks


def write_srt(chunks: list[list[dict]], path: Path) -> None:
    lines = []
    for i, chunk in enumerate(chunks, 1):
        start = fmt_srt_time(chunk[0]["start"])
        end = fmt_srt_time(chunk[-1]["end"])
        text = " ".join(w["word"].strip() for w in chunk).strip()
        lines.append(f"{i}\n{start} --> {end}\n{text}\n")
    path.write_text("\n".join(lines), encoding="utf-8")


def write_ass(chunks: list[list[dict]], path: Path) -> None:
    events = []
    for chunk in chunks:
        for idx, active in enumerate(chunk):
            start = fmt_ass_time(active["start"])
            end = fmt_ass_time(chunk[idx + 1]["start"] if idx + 1 < len(chunk) else active["end"])
            if end == start:
                end = fmt_ass_time(active["end"] + 0.05)
            rendered = []
            for j, w in enumerate(chunk):
                token = escape_ass(w["word"]).upper()
                if not token:
                    continue
                if j == idx:
                    rendered.append(r"{\c&H0000E5FF&\fscx108\fscy108}" + token + r"{\c&H00FFFFFF&\fscx100\fscy100}")
                else:
                    rendered.append(token)
            events.append(f"Dialogue: 0,{start},{end},Viral,,0,0,0,,{' '.join(rendered)}")
    path.write_text(ASS_HEADER + "\n".join(events) + "\n", encoding="utf-8")


def burn_ass(video_path: Path, ass_path: Path, out_video: Path) -> None:
    # Escape Windows drive/colons for libass filter
    ass_escaped = str(ass_path.resolve()).replace("\\", "/").replace(":", "\\:")
    cmd = [
        "ffmpeg", "-y",
        "-i", str(video_path),
        "-vf", f"ass='{ass_escaped}'",
        "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "copy",
        str(out_video),
    ]
    subprocess.run(cmd, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate word-timed Whisper captions (JSON, SRT, ASS) and optionally burn them into video.")
    parser.add_argument("--input", required=True, help="Path to input video or audio file")
    parser.add_argument("--out-dir", default=None, help="Output directory (defaults to input file's directory)")
    parser.add_argument("--model", default="small", choices=["tiny", "base", "small", "medium", "large-v3"], help="Whisper model size")
    parser.add_argument("--language", default=None, help="Optional ISO language code (e.g. en, ur, hi). Omit for auto-detect.")
    parser.add_argument("--max-words", type=int, default=3, help="Max words per caption pop (default: 3)")
    parser.add_argument("--burn", action="store_true", help="Burn captions.ass into a new _captioned.mp4 file via FFmpeg")
    args = parser.parse_args()

    src = Path(args.input).resolve()
    if not src.exists():
        print(f"ERROR: Input file not found: {src}", file=sys.stderr)
        return 1

    out_dir = Path(args.out_dir).resolve() if args.out_dir else src.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"Loading faster-whisper model '{args.model}' (CPU int8)...")
    model = WhisperModel(args.model, device="cpu", compute_type="int8")

    segments, info = model.transcribe(
        str(src),
        language=args.language,
        word_timestamps=True,
        vad_filter=True,
    )
    print(f"Detected language: {info.language} (prob={info.language_probability:.2f})")

    words: list[dict] = []
    full_segments: list[dict] = []
    for seg in segments:
        seg_words = []
        if seg.words:
            for w in seg.words:
                entry = {"word": w.word, "start": round(w.start, 3), "end": round(w.end, 3), "probability": round(w.probability, 3)}
                words.append(entry)
                seg_words.append(entry)
        full_segments.append({"start": round(seg.start, 3), "end": round(seg.end, 3), "text": seg.text.strip(), "words": seg_words})

    json_path = out_dir / "transcript_words.json"
    srt_path = out_dir / "captions.srt"
    ass_path = out_dir / "captions.ass"

    json_path.write_text(json.dumps({"language": info.language, "duration": round(info.duration, 3), "segments": full_segments, "words": words}, indent=2, ensure_ascii=False), encoding="utf-8")

    chunks = build_chunks(words, max_words=args.max_words)
    write_srt(chunks, srt_path)
    write_ass(chunks, ass_path)

    print(f"Saved: {json_path}")
    print(f"Saved: {srt_path}")
    print(f"Saved: {ass_path}")

    if args.burn:
        out_video = out_dir / f"{src.stem}_captioned.mp4"
        print(f"Burning captions into {out_video}...")
        burn_ass(src, ass_path, out_video)
        print(f"Saved captioned video: {out_video}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
