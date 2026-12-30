# Research & Video Production Studio (`c:\research_automation`)

Clean, multi-project AI research, cinema-grade video production, and multi-platform SEO studio for **YouTube, TikTok, Facebook Reels, and Instagram Reels**.

> Start here: see [WORKSPACE_INDEX.md](WORKSPACE_INDEX.md) for the live list of all active projects and quick prompts.

---

## Studio Architecture (Easy for Human + AI)

```text
c:\research_automation\
├── README.md                              ← This guide
├── WORKSPACE_INDEX.md                     ← Master registry of ALL projects & routing table
├── .agents/                               ← GLOBAL AI BRAIN (shared across EVERY project!)
│   ├── rules/studio-router.md             ← Auto-routes requests to the right project & enforces quality
│   └── skills/                            ← 18+ shared skills (video, 3D, FFmpeg, Whisper, SEO, Geo)
├── scripts/                               ← GLOBAL reusable studio scripts (FFmpeg, Whisper, lights, SEO)
├── templates/_new-project-template/       ← Copy this to spin up any brand-new channel or client
└── projects/                              ← EVERY channel / niche / car stays 100% self-contained!
    ├── meowtomeal/                        ← YouTube / TikTok / FB 3D Ginger Cat Channel
    │   ├── MEMORY.md                      ← Locked $ chain character, voice, SEO & episode log
    │   ├── assets/                        ← Character sheets, source ref, avatars, banners, exports
    │   ├── research/                      ← YouTube & TikTok viral teardowns
    │   ├── episodes/                      ← ep01/, ep02/, ep03/... (clips, final 1080p MP4, metadata.json)
    │   └── publish-log.md                 ← Manual upload tracker
    ├── cars/                              ← Automotive / Car Edits Studio (CarTok / Reels / Shorts)
    │   ├── MEMORY.md                      ← Real-car VFX optics, zero-AI-tag & CarTok SEO rules
    │   ├── research/                      ← CarTok viral benchmarks & hashtags
    │   ├── vehicles/corolla-b1226/        ← Raw photos, hero plate, 3 ready-to-upload 1080p masters
    │   └── publish-log.md                 ← Car edits upload tracker
    ├── faceless-studio/                   ← USA High-RPM Faceless Channels & Style Cloning Studio
    │   ├── MEMORY.md                      ← 6 free local tools, REAS & 12-Step Cloner rules
    │   ├── prompts/                       ← Distilled REAS + 12-Step Channel Cloner prompt vault
    │   ├── research/                      ← 4-video teardown & Top 6 USA High-RPM niche rankings
    │   ├── styles/                        ← Reusable reverse-engineered Style Bibles
    │   ├── channels/                      ← Dedicated folders for your chosen faceless channel(s)
    │   └── publish-log.md                 ← Manual upload & CTR/RPM tracker
    └── archive/                           ← Legacy research (kept safe, out of the way)
```

---

## Global Shared Toolchain (Available to Every Project)

| Layer | Tools & Skills | Purpose |
| :--- | :--- | :--- |
| **Live Research** | `scripts/youtube_autocomplete.py`, Zapier YouTube (read-only), HasData TikTok MCP (`tiktok-viral-research`), `yt-dlp` | Real-time US/global search keywords, viral competitor teardowns, hooks & hashtags |
| **Visual & 3D Generation** | Google Flow (`flow-connector`), **HyperFrames**, **Three.js Skills** (7 skills), Canva MCP, OpenCV/NumPy optical VFX | 7-pillar photorealistic 3D animation, real-car optical light shows, thumbnails & motion graphics |
| **Post-Production & Audio** | **FFmpeg 9.1** (`ffmpeg-skill`), `PySceneDetect`, `scripts/assemble_video.py`, `scripts/whisper_captions.py`, `scripts/synth_car_lights_beat.py` | Anti-glitch scene chaining, unified color grading, `-14 LUFS` mastering, copyright-free beats, metadata stripping |
| **SEO / AEO / GEO Packs** | `youtube-shorts`, `tiktok-viral-research`, `facebook-reels`, `audience-geo-targeting` | Ready-to-paste titles, descriptions, 15 YouTube tags, pinned comments, captions & hashtags for **manual native uploads** |

---

## Quick Commands (Windows PowerShell)

```powershell
# 1. Live US YouTube Search Autocomplete research
.\.venv\Scripts\python.exe .\scripts\youtube_autocomplete.py "ginger cat" "cat cooking"

# 2. Extract clean last frame for seamless scene chaining
.\.venv\Scripts\python.exe .\scripts\extract_last_frame.py --input "projects\meowtomeal\episodes\ep04\clips\scene01.mp4"

# 3. Assemble clips with unified cinematic color grade + -14 LUFS + QA frames
.\.venv\Scripts\python.exe .\scripts\assemble_video.py --clips-dir "projects\meowtomeal\episodes\ep04\clips" --output "projects\meowtomeal\episodes\ep04\master_graded.mp4" --aspect 9:16 --fps 30 --grade cinematic

# 4. Generate Whisper word-level captions & burn into video
.\.venv\Scripts\python.exe .\scripts\whisper_captions.py --input "projects\meowtomeal\episodes\ep04\master_graded.mp4" --out-dir "projects\meowtomeal\episodes\ep04" --model small --burn
```
