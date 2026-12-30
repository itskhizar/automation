"""
Free Neural Voiceover + Exact Millisecond Word-Level Timestamp Generator (edge-tts + FFmpeg)
Outputs:
  - voiceover_raw.mp3
  - voiceover_master.wav (48kHz stereo, normalized to -14 LUFS)
  - voiceover_words.json (exact millisecond word & sentence timings for HyperFrames/Three.js/GSAP sync!)
  - voiceover.srt (clean subtitles)

Recommended High-Retention USA English Voices:
  - en-US-AndrewNeural        (Warm, authoritative documentary / explainer — best overall!)
  - en-US-BrianNeural         (Deep, calm, trustworthy — Magnates / Fern / Finance / History!)
  - en-US-ChristopherNeural   (Crisp, punchy — Zack D. / Rick's Clips / Shorts!)
  - en-US-GuyNeural           (Energetic YouTube storyteller)
  - en-US-AvaNeural           (Natural, clear female narrator)
"""
import argparse
import asyncio
import json
import os
import subprocess
import edge_tts


def ms_to_srt(ms: int) -> str:
    h = ms // 3600000
    m = (ms % 3600000) // 60000
    s = (ms % 60000) // 1000
    rem = ms % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{rem:03d}"


async def synth(text: str, voice: str, rate: str, pitch: str, out_dir: str):
    os.makedirs(out_dir, exist_ok=True)
    raw_mp3 = os.path.join(out_dir, "voiceover_raw.mp3")
    master_wav = os.path.join(out_dir, "voiceover_master.wav")
    words_json = os.path.join(out_dir, "voiceover_words.json")
    srt_path = os.path.join(out_dir, "voiceover.srt")

    communicate = edge_tts.Communicate(
        text=text,
        voice=voice,
        rate=rate,
        pitch=pitch,
        boundary="WordBoundary",
    )

    words = []
    with open(raw_mp3, "wb") as audio_file:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_file.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                start_ms = int(chunk["offset"] / 10000)
                dur_ms = int(chunk["duration"] / 10000)
                words.append(
                    {
                        "word": chunk["text"],
                        "start_ms": start_ms,
                        "end_ms": start_ms + dur_ms,
                        "start_s": round(start_ms / 1000.0, 3),
                        "end_s": round((start_ms + dur_ms) / 1000.0, 3),
                    }
                )

    # Normalize audio cleanly to broadcast -14 LUFS 48kHz stereo WAV
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", raw_mp3,
            "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
            "-ar", "48000", "-ac", "2",
            master_wav, "-loglevel", "error",
        ],
        check=True,
    )

    # Build clean 4-word SRT cues for captions
    srt_lines = []
    chunk_size = 4
    cue_idx = 1
    for i in range(0, len(words), chunk_size):
        grp = words[i : i + chunk_size]
        if not grp:
            continue
        srt_lines.append(str(cue_idx))
        srt_lines.append(f"{ms_to_srt(grp[0]['start_ms'])} --> {ms_to_srt(grp[-1]['end_ms'])}")
        srt_lines.append(" ".join(w["word"] for w in grp))
        srt_lines.append("")
        cue_idx += 1

    with open(srt_path, "w", encoding="utf-8") as f:
        f.write("\n".join(srt_lines))

    total_s = words[-1]["end_s"] if words else 0.0
    payload = {
        "voice": voice,
        "rate": rate,
        "pitch": pitch,
        "word_count": len(words),
        "duration_s": total_s,
        "master_wav": master_wav,
        "srt_path": srt_path,
        "words": words,
    }
    with open(words_json, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    print(f"VOICEOVER_OK: {master_wav} ({len(words)} words, {total_s:.2f}s)")
    print(f"TIMESTAMPS_OK: {words_json}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--text", help="Direct text string to narrate")
    p.add_argument("--text-file", help="Path to plain-text script file")
    p.add_argument("--out-dir", required=True, help="Output directory")
    p.add_argument("--voice", default="en-US-AndrewNeural")
    p.add_argument("--rate", default="+0%")
    p.add_argument("--pitch", default="+0Hz")
    args = p.parse_args()

    if args.text_file:
        text = open(args.text_file, encoding="utf-8").read().strip()
    elif args.text:
        text = args.text.strip()
    else:
        raise SystemExit("Provide --text or --text-file")

    asyncio.run(synth(text, args.voice, args.rate, args.pitch, args.out_dir))


if __name__ == "__main__":
    main()
