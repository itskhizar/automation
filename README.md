# Multi-Platform Social Media Research & Video Automation Workspace

End-to-end AI research, studio-grade video generation, post-production, and social scheduling workspace for **YouTube Shorts, TikTok, Instagram Reels, and Facebook Reels**.

## Stack Installed in This Workspace

| Layer | Tools & Repos | Purpose |
| :--- | :--- | :--- |
| **Research** | HasData MCP (`tiktok-research` + expandable to YT/IG/FB), Zapier YouTube, `yt-dlp` | Pull trending videos, transcripts, hooks, viewer comments, SEO keywords & hashtags |
| **Video & 3D Generation** | Google Flow (`flow-connector` MCP), **HyperFrames** (`heygen-com/hyperframes`), **Three.js Skills** (`CloudAI-X/threejs-skills`), Canva MCP | Generate realistic 9:16 video clips, PBR 3D scenes, motion graphics, and thumbnails |
| **Editing & Quality** | **FFmpeg 9.1** + `kajisho5/ffmpeg-skill`, `PySceneDetect`, `cinematic-realism-quality` | Trim AI artifacts, chain last frames, unify color grading, normalize to `-14 LUFS`, export QA frames |
| **Captions & Audio** | **Whisper** (`faster-whisper` in `.venv`) + `whisper-caption-pipeline` | Word-level JSON/SRT timestamps + bold safe-zone `.ass` viral captions |
| **Scheduling & Publishing** | Buffer (MCP / Zapier) + Google Drive media staging | Schedule platform-tailored videos with researched titles, descriptions, and tags |

## Project Layout

* `.agents/skills/` — Workspace Antigravity skills:
  * `cinematic-realism-quality` — 7-pillar visual quality standard (PBR materials, soft shadows, HDRI lighting, planar reflections, volumetric fog, particle systems, color grading) + zero-glitch combo-scene protocol
  * `cross-platform-video-pipeline` — Master 6-stage automation blueprint
  * `tiktok-viral-research` — Live TikTok niche/competitor/comment research
  * `whisper-caption-pipeline` — Local `faster-whisper` transcription & viral caption burn-in
  * `ffmpeg-skill` (from `kajisho5/ffmpeg-skill`) — Local FFmpeg editing recipes
  * `threejs-*` (from `CloudAI-X/threejs-skills`) — Materials, lighting, shaders, postprocessing, textures, animation, fundamentals
  * HyperFrames skills (`hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`)
* `scripts/` — Ready-to-run automation scripts:
  * `scripts/extract_last_frame.py` — Clean last-frame extractor for seamless Google Flow `frame-to-video` chaining
  * `scripts/assemble_video.py` — Anti-glitch clip normalizer, stitcher, unified cinematic color grader, `-14 LUFS` audio master, and QA frame exporter
  * `scripts/whisper_captions.py` — Word-timed Whisper transcriber (`JSON`, `SRT`, bold viral `ASS`) + optional FFmpeg burn-in
* `research/{youtube,tiktok,instagram,facebook}/` — Platform-organized research reports
* `episodes/` — Per-episode storyboards, raw clips, graded masters, captions, QA frames, and `metadata.json`
* `brand/` — Brand voice, character sheets, handles, and style locks
* `schedules/` — Content calendar and Buffer publishing log
* `assets/` — Shared channel visuals & avatars

## Quick Commands (Windows PowerShell)

```powershell
# 1. Check HyperFrames environment
npx.cmd hyperframes doctor

# 2. Extract clean last frame for Google Flow Scene N+1 chaining
.\.venv\Scripts\python.exe .\scripts\extract_last_frame.py --input "episodes\ep01\clips\scene01.mp4"

# 3. Assemble combo clips with unified cinematic color grade + QA frames
.\.venv\Scripts\python.exe .\scripts\assemble_video.py --clips-dir "episodes\ep01\clips" --output "episodes\ep01\master_graded.mp4" --aspect 9:16 --fps 30 --grade cinematic

# 4. Generate Whisper word-level captions & burn into master video
.\.venv\Scripts\python.exe .\scripts\whisper_captions.py --input "episodes\ep01\master_graded.mp4" --out-dir "episodes\ep01" --model small --burn
```
