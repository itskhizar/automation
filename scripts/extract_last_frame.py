#!/usr/bin/env python3
"""
Extract the cleanest ending frame from a Google Flow / Veo clip so Scene N+1
can chain directly via `flow-frame-to-video` with zero jump-cut or style drift.
"""

import argparse
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract clean last frame from a video clip for frame-to-video chaining.")
    parser.add_argument("--input", required=True, help="Input MP4 clip path")
    parser.add_argument("--output", default=None, help="Output PNG path (defaults to <input>_lastframe.png)")
    parser.add_argument("--offset", type=float, default=0.15, help="Seconds before end of clip (default: 0.15s)")
    args = parser.parse_args()

    src = Path(args.input).resolve()
    if not src.exists():
        print(f"ERROR: File not found: {src}", file=sys.stderr)
        return 1

    out = Path(args.output).resolve() if args.output else src.with_name(f"{src.stem}_lastframe.png")
    cmd = [
        "ffmpeg", "-y",
        "-sseof", f"-{abs(args.offset):.3f}",
        "-i", str(src),
        "-frames:v", "1",
        "-q:v", "1",
        str(out),
    ]
    subprocess.run(cmd, check=True)
    print(f"Extracted last frame: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
