# Faceless Studio — Master Production Memory & Reverse-Engineering Brain

> **READ & UPDATE RULE:** Read this file before researching, reverse-engineering, or creating ANY faceless YouTube Long-Form or Shorts video. All global studio skills in `.agents/skills/` apply automatically.

---

## 1. Studio Stack (100% Free Local Code-to-Video Engine)

### 6 Free Core Local Tools (ALL Installed & Verified)
1. **Node.js & npm** — Runs Vite, Three.js, HyperFrames, GSAP, and headless capture scripts.
2. **Python 3.12 (`.venv`)** — Runs `edge-tts`, Whisper captions, FFmpeg orchestration, OpenCV QA, and US YouTube Autocomplete.
3. **`edge-tts`** (`scripts/generate_voiceover.py`) — Free Microsoft neural English voices (`en-US-AndrewNeural`, `en-US-BrianNeural`, `en-US-ChristopherNeural`) with **exact millisecond word timestamps** (`voiceover_words.json` + `.srt`) normalized to `-14 LUFS`.
4. **FFmpeg 9.1** — Audio mastering (`-14 LUFS`), SFX mixing, unified color grade, metadata stripping (`-map_metadata -1`), H.264 `yuv420p` 1080p/4K export.
5. **Google Chrome / Chromium** — Headless 1080p / 9:16 WebGL & HTML5 rendering + `webapp-testing` console/visual verification.
6. **`yt-dlp`** — Ingests reference YouTube videos, thumbnails, metadata & transcripts for frame-by-frame reverse engineering.

### Installed Global Video & Reverse-Engineering Skills (`.agents/skills/`)
- **Reverse Engineering & Ingestion:** `faceless-style-cloner`, `faceless-18-styles-library`, `rea-video`, `watch`, `ingest-youtube`
- **3D / Motion / Animation Code Engines:** `threejs-*` (7 skills), `hyperframes`, `hyperframes-cli`, `media-use`, `gsap-core`, `gsap-timeline`, `canvas-procedural-animation`, `character-rigging`, `d3-viz`
- **Directing, Cinematography & Audio:** `shot-director`, `still-to-film`, `cinematic-realism-quality`, `sound-effects`, `ffmpeg-skill`, `whisper-caption-pipeline`
- **Visual QA & Critique:** `webapp-testing`, `plan-critique`, `character-animation-qa`
- **USA Algorithm, SEO, AEO & GEO:** `youtube-shorts`, `tiktok-viral-research`, `facebook-reels`, `audience-geo-targeting`

---

## 2. Two Master Production Workflows (Learned from All 4 Reference Videos)

1. **Track A — Code-Driven Animation (REAS — Videos 1, 2 & 3):**
   - Download 2–4 reference videos → extract frames/contact sheets (`watch` + `rea-video`) → build `STYLE_BIBLE.md` in `projects/faceless-studio/styles/<style>/` → generate script + `edge-tts` millisecond timestamps → build modular code engine (Three.js / HyperFrames / GSAP / Canvas) → run headless `webapp-testing` → run **Independent 10-Category Critique Review (`/10`)** comparing rendered beats side-by-side against reference frames → fix any score `< 8/10` → render crisp 1080p/4K MP4!
2. **Track B — Faceless Channel Formula Cloner (Video 4):**
   - Extract channel formula from 5–10 top breakout videos (audience, 0–30s hook, 2+ open loops, last-20% payoff, "never does" rules) → pick brandable channel name & 10 untouched ideas → write original 130–150 WPM prose script → style-lock visuals (`#0-00` timecoded scenes or code engine) → design competitor-beating high-CTR thumbnail (exact text-formula analysis) → output full manual-upload SEO/AEO/GEO pack!

---

## 3. USA High-RPM / High-CTR Algorithm Guardrails (2026–2027)

- **Monetization Target (Before Feb 1, 2027):** 1,000 subscribers + **4,000 Long-Form watch hours** (fastest & highest-earning path via 8–16 min USA English videos!) OR 10M Shorts views.
- **YPP Originality & Anti-Slop Rule (CRITICAL):** Never publish raw AI slideshow spam or copied scripts. Every video MUST have:
  - Original researched narrative angle & verified facts
  - Code-rendered custom visuals / dynamic camera movement (`shot-director` / `still-to-film` / Three.js / HyperFrames)
  - Pattern interrupts every 4–8 seconds (Shorts) or 15–25 seconds (Long-Form)
  - Clean `-14 LUFS` voiceover + SFX layers (`sound-effects`)
- **CTR Formula (8%–14% Target):** 1 bold visual focal point + curiosity gap + max 2–4 high-contrast thumbnail words + `< 60 char` front-loaded stakes title (zero clickbait mismatch in first 15s!).
- **Publishing Mode:** **100% Manual Native Uploads Only** (YouTube Studio / TikTok / Facebook Reels).

---

## 4. Selected Channel(s) & Active Style Bibles

- **Active Faceless Channel:** *(Pending user niche selection from `research/usa-high-rpm-faceless-niches-2026-12-30.md` — once chosen, create `channels/<channel-slug>/`!)*
- **Verified Style Bible #1 — Zack D. Films 3D Micro-Explainer (`styles/zack-d-films/`):**
  - Style Bible: `styles/zack-d-films/STYLE_BIBLE.md` (reverse-engineered frame-by-frame from `l6wc3_g3phc`)
  - Reusable SwiftShader WebGL Renderer: `scripts/render_3d_scene.mjs` (works on Intel HD 3000 / any CPU via ANGLE SwiftShader + direct CDP JPEG streaming to FFmpeg H.264 `1080×1920` `-map_metadata -1`, supports `--preview` for visual QA rounds and `--render` with `--scale 0.6667` HD→1080p Lanczos)
  - Critical Three.js r188 Lessons Locked In:
    - Bundle `three.module.js` + `three.core.js` + `RoomEnvironment.js` + `RoundedBoxGeometry.js` locally in `hf/assets/vendor/` (zero CDN dependency).
    - Never stack multiple `MeshPhysicalMaterial` panes with `transmission > 0` — use `transparent: true, clearcoat: 1.0, roughness: 0.04, depthWrite: false` so cracks/reticles/skies stay razor-sharp.
    - Use real 2K NASA Blue Marble satellite textures (`earth_atmos_2048.jpg` + `earth_clouds_1024.png`) inside a polar-tilted `earthTiltGroup` (`rotation.x = -1.12`) with `FrontSide` Fresnel rim shader so mid-latitude oceans/continents crown the horizon with zero polar ice glare.
  - Completed Broadcast Master Demo: `styles/zack-d-films/demo-airplane-window-hole/Why_Every_Airplane_Window_Has_A_Tiny_Hole_1080p.mp4` (`30.00s`, `1080×1920`, `24 fps`, `yuv420p`, `-14 LUFS`, 100% pure code!)
- **Verified Style Bible #2 — `@RicksClips3000` 3D Stickman Worlds (`styles/ricks-clips/` — FAST GOOGLE FLOW PIPELINE!):**
  - Style Bible: `styles/ricks-clips/STYLE_BIBLE.md` (reverse-engineered frame-by-frame from `7xS87iActkU` *"Why Perfect Railroads Don't Work"*)
  - **Ultra-Fast Production Pipeline (~10–15 min total per 30s Short vs 2+ hours pure-CPU WebGL!):**
    1. Generate ONE locked 9:16 **Master Character & Style Plate** (`flow-text-to-image`, `nano-banana-pro`) showing the iconic white-round-head ink-outlined comic stickman inside a rich 7-pillar 3D PBR world.
    2. Generate 4 × 8s `9:16` clips (`veo-3.1-fast`, Scene 1 via `flow-frame-to-video` from the master plate, Scenes 2–4 via `flow-ingredients-to-video` referencing the master plate — zero morphing, 100% character continuity, zero text inside AI clips!).
    3. Synthesize `en-US-AndrewNeural` voiceover (`+22%` rate) + synced playful marimba/pluck underscore + beat-locked Foley SFX mastered to `-14 LUFS` (`scripts/synth_ricks_ships_audio.py`).
    4. Upscale Lanczos to `1080×1920`, `30 fps`, apply unified 7-pillar ACES color grade, burn 1–2 word popping `@RicksClips3000` ASS captions with crimson/gold emphasis, strip metadata (`-map_metadata -1`) (`scripts/assemble_ricks_ships.py`).
  - Completed Broadcast Master EP 01: `styles/ricks-clips/ep01-why-ships-are-red/Why_Every_Ship_Bottom_Is_Painted_Red_1080p.mp4` (`30.60s`, `1080×1920`, `30 fps`, `-14 LUFS`)!
- **Prompt Vault:**
  - `prompts/reas-reverse-engineer-prompts.md` (REAS V1, V2 & 10-Category Critique)
  - `prompts/channel-clone-12step-prompts.md` (12-Step Channel Cloner, Timecoded Visual Lock, Branding & Thumbnail SEO)
- **Research Reports:**
  - `research/4-videos-deep-teardown-2026-12-30.md`
  - `research/usa-high-rpm-faceless-niches-2026-12-30.md`
