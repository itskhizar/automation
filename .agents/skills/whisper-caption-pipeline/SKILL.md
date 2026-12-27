---
name: whisper-caption-pipeline
description: >-
  Generate accurate word-level transcripts, SRT subtitles, and bold animated
  TikTok/Shorts/Reels ASS captions from any video or audio file using local
  faster-whisper + FFmpeg. Use when adding viral burned-in captions, syncing
  B-roll/motion graphics to speech, or extracting transcripts for research.
---

# Whisper Word-Level Transcription & Viral Caption Skill

Use the local Python virtual environment (`c:\research_automation\.venv`) with
**`faster-whisper`** (CTranslate2 INT8 CPU-optimized Whisper — ~4x faster than
base OpenAI Whisper with identical accuracy and true word-level timestamps) and
**FFmpeg** to transcribe videos and burn in clean, safe-zone viral captions.

## 1. Quick Commands

Generate `.srt`, word-timed `.json`, and styled viral 9:16 `.ass` captions from
any video or audio file:

```powershell
.\.venv\Scripts\python.exe .\scripts\whisper_captions.py --input "episodes\demo\master.mp4" --out-dir "episodes\demo" --model base
```

Burn the generated `.ass` captions into the master video with FFmpeg:

```powershell
.\.venv\Scripts\python.exe .\scripts\whisper_captions.py --input "episodes\demo\master.mp4" --out-dir "episodes\demo" --model small --burn
```

## 2. Model Selection Guide (CPU-Friendly)

| Model | Speed (CPU) | Best For |
| :--- | :--- | :--- |
| `tiny` / `base` | Very Fast | Quick English Shorts drafts & fast testing |
| `small` | Balanced (**Recommended**) | Clean English + Urdu/Hindi/Hinglish viral Reels & Shorts |
| `medium` | Slower, High Accuracy | Accented dialogue, mixed Urdu/English scripts, long-form |

## 3. Safe-Zone Viral Caption Rules (1080×1920 Vertical)

All social platforms place UI overlays over the bottom ~22% and right ~15% of
vertical video:
* Place captions in the **lower-center safe zone** (`MarginV=420`,
  `MarginL=80`, `MarginR=140`) so TikTok, YouTube Shorts, Instagram Reels, and
  Facebook Reels UI buttons NEVER cover the words.
* Chunk captions into **2–4 words per pop** with active-word yellow highlight
  (`&H0000E5FF`) over bold white text (`&H00FFFFFF`) and thick black stroke
  (`Outline=6`).
* Output `transcript_words.json` alongside `.srt` and `.ass` so **HyperFrames**
  or motion-graphics templates can sync title cards and kinetic B-roll to exact
  spoken timestamps.
