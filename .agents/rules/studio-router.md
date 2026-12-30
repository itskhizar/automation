# Studio Multi-Project Router & Premium Quality Rule

This workspace (`c:\research_automation`) is a **multi-project AI research & cinema-grade video production studio**. Follow these rules on EVERY request:

## 1. Always Route to the Right Project First
1. Read `WORKSPACE_INDEX.md` to identify which project folder owns the request:
   - **MeowToMeal / Ginger Cat / YouTube Shorts & 3D Cat Cartoons** → `projects/meowtomeal/` (also load `.agents/skills/meowtomeal-production-memory/SKILL.md` + `projects/meowtomeal/MEMORY.md`).
   - **Cars / Car Edits / Corolla `B 1226` / CarTok / Vehicle Light Shows** → `projects/cars/` (load `projects/cars/MEMORY.md`, and put vehicle-specific files under `projects/cars/vehicles/<vehicle-slug>/`).
   - **Faceless YouTube Channels / Reverse-Engineered Animation Styles (Rick's Clips, Fern, Magnates Media, Zack D, Vox, Zelva, Geo Globe, etc.)** → `projects/faceless-studio/` (load `projects/faceless-studio/MEMORY.md` + `.agents/skills/faceless-style-cloner/SKILL.md` + `.agents/skills/faceless-18-styles-library/SKILL.md`).
   - **Any New Channel, Client, or Niche** → Copy `templates/_new-project-template/` to `projects/<new-slug>/`, register it in `WORKSPACE_INDEX.md`, and keep all of its assets, research, episodes, and logs strictly inside `projects/<new-slug>/`.
2. **Never dump project-specific assets, videos, or research into the workspace root.** Every file belongs inside its project folder under `projects/<project>/`.

## 2. Global Skills & Scripts Apply to EVERY Project
All skills in `.agents/skills/` and scripts in `scripts/` are **shared global studio tools**. Always apply every relevant skill to deliver premium, broadcast-ready work regardless of which project is active:
- **Live Research First:** `scripts/youtube_autocomplete.py`, Zapier YouTube read-only search, `tiktok-viral-research` (HasData MCP), `yt-dlp`.
- **Visual & Audio Craft:** `cinematic-realism-quality` (7 pillars + zero-glitch continuity), `ffmpeg-skill`, `hyperframes`, `threejs-*`, `whisper-caption-pipeline`, `scripts/assemble_video.py`, `scripts/extract_last_frame.py`.
- **Platform SEO / AEO / GEO:** `youtube-shorts`, `tiktok-viral-research`, `facebook-reels`, `audience-geo-targeting`.

## 3. Publishing Policy (Manual Native Uploads Default)
- **Default Mode: MANUAL NATIVE PUBLISHING ONLY.** Do **not** auto-schedule or auto-publish via Buffer or Zapier unless the user explicitly asks to re-enable automation for a specific channel.
- For every finished video, always deliver:
  1. The QA-verified 1080p/4K MP4 (metadata stripped via `-map_metadata -1`, `-14 LUFS` audio, broadcast H.264 `yuv420p`) saved inside the project folder.
  2. A clean **copy-paste SEO/AEO/GEO metadata pack** (YouTube Title, Description, 15 ordered Tags, Pinned Comment, Category, Language; TikTok Caption + 5 Hashtags; Facebook Reels Caption + 1–3 Hashtags; best manual upload time).
- After finishing any research report or video, update that project's `MEMORY.md` and `publish-log.md`.
