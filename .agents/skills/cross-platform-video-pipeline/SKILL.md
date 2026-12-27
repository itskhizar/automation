---
name: cross-platform-video-pipeline
description: >-
  End-to-end video research, generation, post-production, and multi-platform
  SEO packaging workflow for YouTube Shorts, TikTok, Instagram Reels, and
  Facebook Reels using Google Flow, HyperFrames, Three.js, FFmpeg, Whisper,
  Canva, and Buffer.
---

# End-to-End Multi-Platform Video Automation Pipeline

Follow this 6-stage workflow for every episode in `episodes/<episode-slug>/`:

## Stage 1: Mandatory Live Research First (NEVER Guess Titles or Keywords)
Before drafting ANY script, title, description, or tags, ALWAYS run live
discovery across your connected tools and summarize the top 5 keyword phrases &
hook patterns:
1. **Live US YouTube Search Autocomplete (Free):** Run
   `.\.venv\Scripts\python.exe .\scripts\youtube_autocomplete.py "<seed 1>" "<seed 2>" --country us`
   to capture exact phrases USA viewers are typing today.
2. **Live YouTube Viral Rankings (Zapier YouTube MCP):** Call
   `youtube_find_video` (`order: viewCount`, `region_code: US`,
   `relevance_language: en`, recent window) + `yt-dlp --dump-json` on top
   breakout outliers to extract proven titles, tags, durations, and categories.
3. **Live TikTok Viral Data (HasData TikTok MCP):** Run `tiktok-viral-research`
   to pull breakout videos, hooks, hashtags, and viewer comments.
4. **Live Own-Channel Learning (Buffer MCP):** Call `buffer` →
   `get_aggregated_post_metrics` and `list_posts` to see which hooks, formats,
   and lengths performed best on your own channels so quality improves every day.
5. **Optional Live Browser Check:** Use the built-in `browser` subagent for
   Google Trends or competitor inspection when deeper visual research is needed.
6. Save platform reports in `research/{youtube,tiktok,instagram,facebook}/`.

## Stage 2: Script, Storyboard & 7-Pillar Visual Bible
Create `episodes/<episode-slug>/storyboard.md` containing:
1. **Locked Environment & HDRI Lighting Bible** (identical across every cut).
2. **7-Pillar Visual Spec** (from `cinematic-realism-quality`):
   - PBR materials, soft shadows, HDRI lighting, planar reflection, volumetric
     fog, particle system, unified color grading.
3. **Shot List (5–8s beats)** — one clear physical action per beat, explicit
   start/end poses, zero in-video AI text.

## Stage 3: Video & 3D Asset Generation
1. **AI Video Scenes (Google Flow / `flow-connector` MCP)**:
   - Always check `flow_status` first (`extensionConnected: true`, side panel
     open on Free plan).
   - Generate Scene 1 with `flow-ingredients-to-video` (passing character/style
     sheets) or `flow-text-to-video` in `9:16`.
   - For direct continuations, extract Scene N's last frame via:
     `.\.venv\Scripts\python.exe .\scripts\extract_last_frame.py --input episodes\<slug>\clips\scene01.mp4`
     and feed it into `flow-frame-to-video` for Scene N+1.
2. **3D Motion Graphics / Titles / Overlays (HyperFrames + Three.js)**:
   - Use `npx.cmd hyperframes` + the installed `threejs-*` skills for crisp
     PBR 3D intros, product showcases, animated title cards, and kinetic B-roll
     with zero AI text distortion.

## Stage 4: Anti-Glitch Assembly, Color Grading & Whisper Captions
1. **Normalize, Stitch, Color-Grade & QA** (`scripts/assemble_video.py`):
   ```powershell
   .\.venv\Scripts\python.exe .\scripts\assemble_video.py `
     --clips-dir "episodes\<slug>\clips" `
     --output "episodes\<slug>\master_graded.mp4" `
     --aspect 9:16 --fps 30 --grade cinematic
   ```
2. **Visual Glitch Check**: Inspect `episodes/<slug>/qa_frames/` (start/mid/end
   of every clip) to confirm zero morphing, clean shadows, and complete action.
3. **Word-Level Whisper Captions + Burn-In** (`scripts/whisper_captions.py`):
   ```powershell
   .\.venv\Scripts\python.exe .\scripts\whisper_captions.py `
     --input "episodes\<slug>\master_graded.mp4" `
     --out-dir "episodes\<slug>" --model small --burn
   ```
4. **Thumbnail / Cover (Canva MCP)**: Generate matched YouTube Shorts / Reels
   cover artwork using the Canva plugin when needed.

## Stage 5: Cross-Platform Research-Based SEO Pack (`metadata.json`)
ALWAYS load and follow all 3 platform skills side-by-side from the exact same
rendered MP4 so nothing is missed:
* **YouTube Shorts** (`youtube-shorts` skill): `<60 char` front-loaded keyword
  title, 125–150 char keyword-first description, 3–5 bottom hashtags, 5–15
  ordered tags (`<500 chars`), pinned comment.
* **TikTok** (`tiktok-viral-research` skill): spoken + Frame-1 on-screen hook
  keywords, searchable caption, 4–5 researched hashtags.
* **Facebook Reels** (`facebook-reels` skill): scroll-stop Line-1 hook (no ALL
  CAPS / no engagement bait), short conversational context + genuine question,
  1–3 relevant hashtags (no `#fyp` / `#viral`), `metadata.facebook.type = "reel"`.

Save all 3 platform payloads cleanly in `episodes/<episode-slug>/metadata.json`.

## Stage 6: Scheduling & Publishing via Buffer MCP
1. Call `buffer` → `get_account` (get `organizationId` & `currentTime`) and
   `list_channels` (never guess `channelId`).
2. Upload the final captioned 9:16 H.264 MP4 (<100 MB) using Buffer
   `upload_client_file` (or `upload_asset`), wait until processing completes via
   `list_assets`, and attach the returned `assetId`.
3. Preview every platform's title, description, tags/hashtags, and scheduled
   `dueAt` (or `addToQueue`) for the user and **wait for explicit approval**
   before calling `create_post`.
4. Log scheduled post IDs, timestamps, and manual YouTube Studio tags/pinned
   comment in `schedules/publish-log.md`.
