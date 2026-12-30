# Studio Workspace Index (`c:\research_automation`)

> **Human + AI Master Registry:** One glance tells both you and Antigravity where every channel/project lives, which memory file to load, and which global tools apply.

---

## Active Projects (`projects/`)

| Project | Folder | Memory File | What Goes Here | Target Platforms & Publishing |
| :--- | :--- | :--- | :--- | :--- |
| **MeowToMeal** (3D Ginger Cat Chef) | `projects/meowtomeal/` | [MEMORY.md](file:///c:/research_automation/projects/meowtomeal/MEMORY.md) | `$` chain character sheets, avatars/banners, YouTube & TikTok research, Shorts & Long-Form episodes (`episodes/ep01...`) | YouTube Shorts + Long-Form (USA Tier-1), Facebook Reels, TikTok · **Manual Native Upload** |
| **Cars Studio** (Automotive Edits) | `projects/cars/` | [MEMORY.md](file:///c:/research_automation/projects/cars/MEMORY.md) | Real-car photos, dusk/night plates, beat-synced light edits, copyright-free beats, CarTok research (`vehicles/corolla-b1226/`) | TikTok (PK + Global CarTok), Instagram/Facebook Reels, YouTube Shorts · **Manual Native Upload** |
| **Faceless Studio** (USA High-RPM Animation & Docs) | `projects/faceless-studio/` | [MEMORY.md](file:///c:/research_automation/projects/faceless-studio/MEMORY.md) | 18 viral animation/doc style blueprints, REAS & 12-Step Channel Cloner prompt vault, USA high-RPM niche rankings, future faceless channels (`channels/`, `styles/`) | YouTube Long-Form (USA Tier-1 High RPM) + Shorts · **Manual Native Upload** |
| **Archive** (Legacy Research) | `projects/archive/` | — | Older Dec 15 / misc channel research kept safely out of the way | Reference only |

---

## Global Shared Brain & Tools (Used by ALL Projects)

| Folder | Purpose |
| :--- | :--- |
| `.agents/rules/studio-router.md` | Auto-loaded global rule: routes every request to the right project folder & enforces premium quality |
| `.agents/skills/` | **35 shared skills:** `faceless-style-cloner`, `faceless-18-styles-library`, `rea-video`, `watch`, `ingest-youtube`, `shot-director`, `still-to-film`, `gsap-core`, `gsap-timeline`, `plan-critique`, `webapp-testing`, `canvas-procedural-animation`, `character-rigging`, `character-animation-qa`, `d3-viz`, `sound-effects`, `threejs-*` (7), `hyperframes`, `hyperframes-cli`, `media-use`, `cinematic-realism-quality`, `cross-platform-video-pipeline`, `ffmpeg-skill`, `whisper-caption-pipeline`, `youtube-shorts`, `tiktok-viral-research`, `facebook-reels`, `audience-geo-targeting`, `meowtomeal-production-memory` |
| `scripts/` | **Reusable studio scripts:** `generate_voiceover.py` (free `edge-tts` + ms word sync), `assemble_video.py`, `extract_last_frame.py`, `whisper_captions.py`, `youtube_autocomplete.py`, `render_corolla_lights.py`, `synth_car_lights_beat.py` |
| `templates/_new-project-template/` | Instant starter kit (`MEMORY.md`, `publish-log.md`) whenever you start a brand-new channel, niche, or client |

---

## How to Start Anything (Simple Prompts)

- **New MeowToMeal Episode:** *"Research and create EP 4 for MeowToMeal with full YouTube/TikTok/Facebook SEO pack."* → Automatically uses `projects/meowtomeal/` + locked `$` chain character + all global skills.
- **New Car Video:** *"Create a night car edit for my Corolla B 1226 (or new car) with beat-synced lights and viral CarTok tags."* → Automatically uses `projects/cars/` + optical physics scripts + zero-AI-tag rules.
- **New Faceless High-RPM Video / Reverse-Engineer Style:** *"Start my faceless channel in Niche #[N] using Style #[M] and create Episode 1"* or *"Reverse-engineer this YouTube video style [URL] and create a 60s Short about [topic]."* → Automatically uses `projects/faceless-studio/` + `faceless-style-cloner` + `faceless-18-styles-library` + all 35 global skills!
- **Brand-New Project/Channel:** *"Create a new project for [topic/channel] and research the top viral topics."* → Clones `templates/_new-project-template/` into `projects/<slug>/` and adds it to this table.
