#!/usr/bin/env python3
"""
Anti-glitch multi-scene combo video assembler & cinematic color grader (FFmpeg).
Takes ordered scene clips (e.g. scene01.mp4, scene02.mp4, ...), trims AI warm-up/tail
morph frames, normalizes resolution/fps/audio, stitches seamlessly, applies unified
filmic color grading + -14 LUFS loudness normalization, and exports QA frames.
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path


GRADE_PRESETS = {
    "cinematic": "eq=contrast=1.06:brightness=0.01:saturation=1.08,colorbalance=rs=-0.02:gs=0.0:bs=0.03:rh=0.03:gh=0.01:bh=-0.02,unsharp=5:5:0.45:5:5:0.0",
    "warm-gold": "eq=contrast=1.07:brightness=0.01:saturation=1.12,colorbalance=rs=0.02:gs=0.01:bs=-0.02:rh=0.05:gh=0.02:bh=-0.03,unsharp=5:5:0.45:5:5:0.0",
    "moody-teal": "eq=contrast=1.10:brightness=-0.01:saturation=1.04,colorbalance=rs=-0.04:gs=0.01:bs=0.05:rh=0.04:gh=0.01:bh=-0.02,unsharp=5:5:0.5:5:5:0.0",
    "neutral": "eq=contrast=1.03:saturation=1.03,unsharp=5:5:0.35:5:5:0.0",
}


def ffprobe_duration(path: Path) -> float:
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(path),
    ]
    out = subprocess.check_output(cmd, text=True).strip()
    return float(out)


def has_audio(path: Path) -> bool:
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "a",
        "-show_entries", "stream=codec_type",
        "-of", "json",
        str(path),
    ]
    data = json.loads(subprocess.check_output(cmd, text=True))
    return bool(data.get("streams"))


def normalize_clip(src: Path, dst: Path, width: int, height: int, fps: int, trim_start: float, trim_end: float) -> float:
    dur = ffprobe_duration(src)
    start = min(trim_start, max(0.0, dur * 0.1))
    end = max(start + 0.5, dur - trim_end)
    clipped_dur = end - start

    vf = f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},setsar=1,fps={fps}"
    fade_out_start = max(0.0, clipped_dur - 0.04)

    if has_audio(src):
        cmd = [
            "ffmpeg", "-y",
            "-ss", f"{start:.3f}", "-to", f"{end:.3f}",
            "-i", str(src),
            "-vf", vf,
            "-af", f"afade=t=in:st=0:d=0.04,afade=t=out:st={fade_out_start:.3f}:d=0.04",
            "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k",
            str(dst),
        ]
    else:
        # Inject silent stereo track so concat never fails on mixed silent/audio clips
        cmd = [
            "ffmpeg", "-y",
            "-ss", f"{start:.3f}", "-to", f"{end:.3f}",
            "-i", str(src),
            "-f", "lavfi", "-t", f"{clipped_dur:.3f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
            "-map", "0:v:0", "-map", "1:a:0",
            "-vf", vf,
            "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k",
            "-shortest",
            str(dst),
        ]
    subprocess.run(cmd, check=True)
    return clipped_dur


def export_qa_frames(clip: Path, qa_dir: Path, stem: str) -> None:
    qa_dir.mkdir(parents=True, exist_ok=True)
    dur = ffprobe_duration(clip)
    points = [("start", min(0.1, dur * 0.1)), ("mid", dur * 0.5), ("end", max(0.0, dur - 0.12))]
    for label, ts in points:
        out_img = qa_dir / f"{stem}_{label}.jpg"
        subprocess.run(
            ["ffmpeg", "-y", "-ss", f"{ts:.3f}", "-i", str(clip), "-frames:v", "1", "-q:v", "2", str(out_img)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble scene clips into a unified, color-graded, glitch-free master MP4.")
    parser.add_argument("--clips-dir", required=True, help="Directory containing ordered scene .mp4 clips")
    parser.add_argument("--output", required=True, help="Output master MP4 path")
    parser.add_argument("--aspect", default="9:16", choices=["9:16", "16:9", "1:1"], help="Target framing")
    parser.add_argument("--fps", type=int, default=30, help="Target frame rate (30 or 60)")
    parser.add_argument("--trim-start", type=float, default=0.12, help="Seconds trimmed from each clip start to remove AI warm-up morphing")
    parser.add_argument("--trim-end", type=float, default=0.10, help="Seconds trimmed from each clip end")
    parser.add_argument("--grade", default="cinematic", choices=list(GRADE_PRESETS.keys()), help="Unified color grade preset")
    parser.add_argument("--lut", default=None, help="Optional path to a .cube 3D LUT file (overrides preset)")
    parser.add_argument("--music", default=None, help="Optional background music file (ducked to -18 dB under speech)")
    parser.add_argument("--music-volume", type=float, default=0.14, help="Background music volume multiplier (default: 0.14)")
    args = parser.parse_args()

    clips_dir = Path(args.clips_dir).resolve()
    clips = sorted(p for p in clips_dir.glob("*.mp4") if not p.name.startswith("_"))
    if not clips:
        print(f"ERROR: No .mp4 clips found in {clips_dir}", file=sys.stderr)
        return 1

    dims = {"9:16": (1080, 1920), "16:9": (1920, 1080), "1:1": (1080, 1080)}
    width, height = dims[args.aspect]

    out_path = Path(args.output).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    work_dir = out_path.parent / "_work"
    qa_dir = out_path.parent / "qa_frames"
    work_dir.mkdir(parents=True, exist_ok=True)

    norm_files = []
    for i, clip in enumerate(clips, 1):
        norm = work_dir / f"norm_{i:02d}_{clip.stem}.mp4"
        print(f"[{i}/{len(clips)}] Normalizing {clip.name}...")
        normalize_clip(clip, norm, width, height, args.fps, args.trim_start, args.trim_end)
        export_qa_frames(norm, qa_dir, f"scene{i:02d}")
        norm_files.append(norm)

    concat_list = work_dir / "concat_list.txt"
    concat_list.write_text("\n".join(f"file '{p.as_posix()}'" for p in norm_files) + "\n", encoding="utf-8")

    stitched = work_dir / "stitched_raw.mp4"
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list), "-c", "copy", str(stitched)], check=True)

    if args.lut:
        lut_escaped = str(Path(args.lut).resolve()).replace("\\", "/").replace(":", "\\:")
        grade_vf = f"lut3d='{lut_escaped}',unsharp=5:5:0.4:5:5:0.0"
    else:
        grade_vf = GRADE_PRESETS[args.grade]

    print(f"Applying unified color grade ({args.lut or args.grade}) + -14 LUFS loudness normalization...")
    if args.music:
        cmd = [
            "ffmpeg", "-y",
            "-i", str(stitched),
            "-stream_loop", "-1", "-i", str(Path(args.music).resolve()),
            "-filter_complex",
            f"[0:v]{grade_vf}[vout];[1:a]volume={args.music_volume}[bg];[0:a][bg]amix=inputs=2:duration=first:dropout_transition=2,loudnorm=I=-14:TP=-1.5:LRA=11[aout]",
            "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-b:a", "192k",
            "-movflags", "+faststart",
            str(out_path),
        ]
    else:
        cmd = [
            "ffmpeg", "-y",
            "-i", str(stitched),
            "-vf", grade_vf,
            "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
            "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-b:a", "192k",
            "-movflags", "+faststart",
            str(out_path),
        ]
    subprocess.run(cmd, check=True)
    print(f"Master rendered: {out_path}")
    print(f"QA frames saved: {qa_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
