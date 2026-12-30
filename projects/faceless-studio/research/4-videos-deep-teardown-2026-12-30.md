# Deep Teardown of All 4 Reference Videos & Antigravity Faceless Ecosystem (2026-12-30)

This document distills every tool, GitHub repo, prompt architecture, reference channel, and workflow methodology extracted directly from the 4 provided YouTube videos (full metadata, descriptions, public prompt docs, and ~19,285 words of transcripts).

---

## 1. Video-by-Video Breakdown

### Video 1 — Goretska AI (`JmR5zS42Bt8` · 1,441,596 views · 22:24 · Nov 30, 2026)
- **Title:** *How I Make ANY Style of Viral 3D Shorts with Antigravity for Free (Like Zelva Studios, Rick Clips)*
- **Core Breakthrough:** No Blender, no After Effects, no paid AI video generators (for most styles). Build deterministic **Three.js + WebGL 3D/2.5D animations in pure code** directly inside **Google Antigravity** (using Gemini 4 Neon / Pro models) by feeding 2–4 downloaded reference videos into a **Reverse Engineer Any Style (REAS)** workflow.
- **5 GitHub Skills Used (ALL now installed in `.agents/skills/`):**
  1. `CloudAI-X/threejs-skills` — Modern Three.js WebGL, lighting, shadows, shaders & outlines
  2. `bradautomates/claude-video` (`skills/watch`) — Extracts keyframes, contact sheets & transcripts so the agent can literally see reference videos & QA renders
  3. `JuneYaooo/rea-video` — Shot-by-shot video reverse engineering into a structured remake blueprint
  4. `AustinZ21/cinematic-skills` (`shot-director`, `still-to-film`) — Pro 3D camera moves (push-ins, Dutch tilts, macro sweeps) & 2.5D parallax
  5. `anthropics/skills` (`webapp-testing`) — Automated headless-Chrome verification catching console/WebGL errors & capturing beat screenshots before final render
- **Channels & Styles Reverse-Engineered:**
  - **Rick's Clips** (2D ink stickmen in painterly 3D worlds)
  - **Netflix-Style Documentaries**
  - **Pixelated 3D Explainers**
  - **"In This Town" Roblox Story Style** (~5M views/Reel)
  - **Zack D. Films** (3D PBR Shorts)
  - **Fern** (5.7M subs, 760M+ views — 3D Noir Long-Form Documentaries) & **Primal Space / Kurzgesagt / Geo Globe**
  - **Zelva Studio** (Cinematic 2.5D hand-drawn parallax storybook Shorts)

---

### Video 2 — Goretska AI V2 (`LM-RnOFuB8Y` · 115,091 views · 23:54 · Dec 17, 2026)
- **Title:** *How I Make ANY Style of Viral 3D Shorts with Antigravity for Free (Like Ricks Clips, Zelva)*
- **Core Upgrade over V1:** Stops token waste & flat/stiff animations by upgrading to a **reusable SKILL.md + Reference Contact Sheet + Modular Code Engine + Independent 10-Category Critique Agent** workflow!
- **5 Additional GitHub Skills Used (ALL now installed in `.agents/skills/`):**
  1. `greensock/gsap-skills` (`gsap-core`, `gsap-timeline`) — Ultra-smooth timeline choreography & easing
  2. `heygen-com/hyperframes` — HTML/CSS/SVG/Canvas to MP4 motion graphics engine
  3. `calesthio/OpenMontage` — Documentary/procedural video suite (curated `canvas-procedural-animation`, `character-rigging`, `character-animation-qa`, `d3-viz`, `sound-effects`)
  4. `serbanghita/plan-critique-skills` (`plan-critique`) — Independent critique pass comparing rendered frames side-by-side against reference frames across 10 scored categories
  5. `sickn33/antigravity-awesome-skills` (`ingest-youtube`) — Direct YouTube ingestion for agents
- **Key Quality Rules Added in V2:**
  - Study EVERY frame (contact sheets + full-res stills + frame measurements) before writing code.
  - Build **separate character views** (front, 3/4, profile, rear) with real joint articulation and facial expression controls — never generic stick figures or stiff puppets.
  - **Independent Critique Agent** scores 10 dimensions out of 10 with side-by-side frame evidence and fixes every gap before exporting.
  - Added styles: **Miko** (7.7M long-form views), **Doomperk** (2.2M long-form views), **Lacopia 3D**, **Geo Globe Tales**, **Magnates Media Documentary**.

---

### Video 3 — Zapiwala AI (`tzK9vMMLlCI` · 147,275 views · 40:47 · Dec 13, 2026)
- **Title:** *How I Make 16 Styles of Viral 3D Shorts with Google Antigravity for Free (Zelva, Rick Clips, Zack D)*
- **Core Breakthrough:** Systematizes the **6 Free Local Tools** (`Node.js/npm`, `Python 3`, **`edge-tts`** for FREE neural narration + millisecond word-level timestamps, `FFmpeg` `-14 LUFS`, `Chrome/Chromium`, `yt-dlp`) + the **5 Agent Skills** + **16 Plug-and-Play Style Blueprints** (all cataloged in `.agents/skills/faceless-18-styles-library/SKILL.md`!).
- **Key Workflow Pattern (The 3-Step Prompt System):**
  1. **Environment & Tools Setup (Once):** Install the 6 free local tools + global skills (DONE in `c:\research_automation`!).
  2. **Style Bible Lock (`SKILL.md`):** Reverse-engineer a reference channel once → save as reusable style module.
  3. **Plug-and-Play Video Generation:** Give any topic + duration + aspect ratio (`9:16` or `16:9`) → `edge-tts` generates narration + exact word timestamps → code engine builds synced scenes → headless Chrome captures frames → `watch` + critique QA → FFmpeg exports broadcast MP4!

---

### Video 4 — AIWaliSarkar (`BPD3i_SyhSg` · 342,221 views · 26:09 · Nov 10, 2026)
- **Title:** *How I Cloned a $1,000/Month Faceless Channel Using FREE Tools*
- **Core Breakthrough:** The **business, packaging & storytelling side** that turns animation into actual YouTube revenue! Instead of guessing topics or thumbnails, he clones the **structural formula** of an existing profitable faceless channel (`UCG5tB_VvgZfOKazn_eM4Lrw`) with 100% original content in **12 systematic steps**:
  1. Pick 5–10 top-performing videos from a winning channel (highest breakout views, not random uploads).
  2. Extract the **Channel Formula** (exact audience desire, repeating topics, tone, 0–30s hook anatomy, 2+ middle open loops, final-20% payoff, title pattern, runtime, and what the channel NEVER does).
  3. Generate **10 original brandable channel names** (never "TV / Official / 2.0").
  4. Generate **10 completely new video ideas** matching the formula (cross-checked so zero overlap with competitor).
  5. Write **130–150 WPM continuous spoken prose script** (verified facts only, no filler).
  6. Generate neural voiceover (`edge-tts` free or ElevenLabs `Brian` voice) + exact timecodes.
  7. Lock a **10-Point Visual Style Lock** from sampled competitor frames (`every 3–5 seconds`), then generate timecoded `#0-00` visual scenes (or code-driven scenes via Track A!).
  8. Assemble & sync visuals precisely to voiceover beats + render clean 1080p MP4.
  9. Generate **3 distinct branding variations** (1:1 Avatar, 2560×1440 Banner verified for mobile safe-zone, 3–5 line Bio).
  10. Run **Competitor Thumbnail Text-Formula Analysis** on 3 top competitor thumbnails (transcribe every visible word, font size, weight, color, position) → generate 1 higher-CTR original thumbnail.
  11. Generate a **complete SEO pack** beating competitor gaps: `<60 char` Title, full Description, 10 ranked Hashtags, 12–15 Search Queries, `<500 char` Tags.
  12. Publish natively on YouTube Studio & track CTR / AVD!

---

## 2. How Our Studio Combines ALL 4 Videos Into One Unbeatable System

Most creators only know **either** Video 1–3 (cool code animation, weak thumbnails/SEO/niche selection) **or** Video 4 (great channel cloning/SEO/thumbnails, generic AI slideshow images that risk YouTube "repetitive content" rejection).

**Your `c:\research_automation` studio now fuses BOTH:**
- **Video 4's Proven Niche, Formula, Script, Competitor Thumbnail & SEO Engine** (maximizes USA CTR, watch time & RPM)
- **Videos 1–3's Code-First Three.js / HyperFrames / GSAP / `edge-tts` / 10-Category Critique Engine** (100% unique visual craft, zero AI slideshow slop, zero monthly AI-video credit burn, 100% YPP-safe!)
