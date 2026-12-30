---
name: faceless-style-cloner
description: >-
  Master end-to-end Reverse Engineer Any Style (REAS) and Faceless YouTube
  Channel Formula Cloning engine built from all 4 reference methodologies
  (Goretska AI V1/V2, Zapiwala 16-Styles, AIWaliSarkar Channel Cloner). Use
  whenever reverse-engineering a viral YouTube channel or animation style,
  building a code-driven 3D/2.5D video in Antigravity, or launching a new
  faceless channel with high-CTR thumbnails and USA high-RPM SEO.
---

# Faceless Style Cloner & Reverse-Engineering Engine

This skill unifies **two proven faceless production tracks** using 100% free local tools (`Node.js`, `Python .venv`, `edge-tts`, `FFmpeg`, `Chrome/Playwright`, `yt-dlp`) and all installed workspace skills (`threejs-*`, `hyperframes`, `gsap`, `rea-video`, `watch`, `cinematic-skills`, `webapp-testing`, `plan-critique`, `ingest-youtube`, `ffmpeg-skill`, `whisper-caption-pipeline`, `cinematic-realism-quality`).

---

## Track A: Reverse Engineer Any Style (REAS) — Code-Driven 3D / 2.5D Animation

Use Track A for **Zero-Blender, Zero-AI-Video-Credits, 100% Deterministic Animation** (Rick's Clips, Fern, Zack D. Films, Vox, Geo Globe, Magnates Media, Zelva 2.5D, Kurzgesagt, Three D Series, etc.):

### Phase 1: Ingest & Study Reference Videos (Never Guess!)
1. Download 2–4 top-performing videos from the reference channel via `yt-dlp` (or `ingest-youtube` + `watch` skill).
2. Extract contact sheets / keyframes (`watch` + `rea-video`) and full transcripts. Inspect the **first 3–5 minutes** or full Short frame-by-frame.
3. Document a permanent `STYLE_BIBLE.md` inside `projects/faceless-studio/styles/<style-slug>/` covering **all 15 visual & directorial dimensions**:
   1. Medium & rendering style (2D, 2.5D painted parallax, 3D PBR, cel-shaded 3D, voxel/blocky, noir, claymation)
   2. Character anatomy, proportions, head construction & line weight
   3. Character rigging, joint articulation & views (front, 3/4, profile, rear)
   4. Facial expressions & emotional transition beats
   5. Exact hex color palette (background, accents, highlights, shadows)
   6. Lighting rig & mood (HDRI, rim lights, noir volumetric beams, cel shadows)
   7. Environment textures, architectural details & atmospheric depth/fog
   8. Camera choreography (`shot-director` — push-ins, whip zooms, Dutch tilts, cutaways, parallax)
   9. Animation timing, anticipation, impact frames, motion streaks & particles
   10. Script pacing, hook (0–3s Shorts / 0–30s Long-Form), open loops & payoff
   11. Typography, callout labels, map arrows & caption styling
   12. Voiceover tone, WPM (130–160 WPM) & SFX rhythm
   13. Aspect ratio (`9:16` 1080×1920 Shorts or `16:9` 1920×1080 Long-Form) & FPS (`30` or `60`)
   14. Reference URLs & measured shot lengths
   15. **What this style NEVER does** (anti-patterns to block)

### Phase 2: Audio-First Narration & Millisecond Sync
1. Write an original high-retention script matching the reference pacing (start directly in the hook — zero generic intros!).
2. Generate crisp neural voiceover + exact millisecond word timestamps via:
   ```powershell
   .\.venv\Scripts\python.exe .\scripts\generate_voiceover.py --text-file script.txt --out-dir <video-dir> --voice en-US-AndrewNeural
   ```
   *(Or use ElevenLabs / user-supplied WAV + `scripts/whisper_captions.py` for word timestamps.)*
3. Lock scene timing directly to `voiceover_words.json` so every cut, camera move, chart, and caption hits the exact syllable.

### Phase 3: Build Reusable Code Animation Engine
1. Choose the optimal code engine from the Style Bible:
   - **3D Worlds / Cutaways / Noir / Stickman-in-3D / Globes:** `Three.js` (`threejs-*` skills) + `cinematic-skills` (`shot-director`) + headless Chrome frame capture.
   - **Editorial / Vox / Magnates / Charts / Kinetic Cards / 2.5D Parallax:** `HyperFrames` (`hyperframes` skill) + `GSAP` (`gsap` skill) + `still-to-film`.
   - **2.5D Storybook / Illustrated Documentary:** Generate style-locked layered plates/backgrounds → animate camera parallax + particle embers/fog + kinetic typography in HyperFrames/GSAP/FFmpeg.
2. Enforce **7-Pillar Realism** (`cinematic-realism-quality`) and avoid stiff puppets, flat placeholders, or static slideshows.
3. Run `webapp-testing` (headless Chrome console & WebGL check) before full frame capture.

### Phase 4: Independent 10-Category Visual Critique Loop (MANDATORY)
Before delivering the final MP4, run a strict critique review (using `plan-critique` or an independent subagent) comparing rendered beat frames **side-by-side against the reference frames** and scoring `/10`:
1. Character design accuracy
2. Character animation & movement fluidity
3. Facial expressions & acting
4. Environment richness & depth
5. Textures, materials & shading
6. Camera composition & movement
7. Motion timing & beat sync
8. Visual effects, lighting & particles
9. Storytelling & hook strength
10. Overall stylistic fidelity

**Rule:** Fix every category scoring `< 8/10` and re-render before exporting the final `-14 LUFS`, H.264 `yuv420p`, `-map_metadata -1` MP4!

---

## Track B: Faceless Channel Formula Cloner (12-Step Launch Blueprint)

Use Track B whenever launching a brand-new faceless channel modeled on an existing profitable channel's **structure, audience psychology, and packaging** (with 100% original scripts, topics, visuals, and branding):

1. **Select 5–10 Top Performer Videos** from the target channel (highest view-to-subscriber breakout ratio, not random uploads).
2. **Extract the Channel Formula:**
   - Exact target audience & core emotional desire
   - Repeating topic pillars & formats
   - Tone, energy & narrator persona
   - Hook structure (`0:00–0:30`), middle open loops (min 2), final 20% payoff
   - Title formula & normal runtime
   - Explicit list of **what the channel NEVER does**
3. **Generate 10 Brandable Channel Names** (short, memorable, handle-ready; never slap "TV / Official / 2.0" on a competitor name; rank Top 3).
4. **Generate 10 Untouched Original Video Ideas** matching the exact formula with Title + Hook + Angle + Payoff.
5. **Write Original 130–150 WPM Script** (continuous natural spoken prose, verified facts only, strong 0–30s hook, 2+ open loops, climax in final 20%).
6. **Generate Voiceover + Exact Timecodes** (`scripts/generate_voiceover.py` → `voiceover_words.json`).
7. **Lock Visual Style & Generate Timecoded Scenes** (`#0-00`, `#0-05`, ... — either Track A code-rendered scenes OR style-locked still plates animated with 2.5D parallax/Ken Burns + SFX in HyperFrames/FFmpeg).
8. **Assemble, Normalize (`-14 LUFS`) & Burn/Export Captions** (`scripts/assemble_video.py` + `scripts/whisper_captions.py`).
9. **Create Original Channel Branding** (3 distinct variations each for 1:1 Avatar, 2560×1440 Banner with mobile safe-zone verification, and Channel Bio).
10. **Competitor Thumbnail Text-Formula Analysis:** Inspect 3 competitor thumbnails, transcribe ALL visible text verbatim (position, size, font weight, color, caps), identify gaps, and produce a **higher-CTR original thumbnail** matching the proven visual psychology without copying pixels.
11. **Complete Manual-Upload SEO/AEO/GEO Package:**
    - SEO Title (`< 60 chars`, primary keyword front-loaded, curiosity gap)
    - Full SEO Description (hook + keyword in first 2 lines, summary, CTA, 3–5 hashtags)
    - 12–15 ranked YouTube Search Queries
    - Comma-separated Tags (`< 500 chars`, primary → variations → long-tail → gap keywords)
    - Pinned Engagement Comment
12. **Manual Native Upload & Memory Update:** Save everything inside `projects/faceless-studio/channels/<channel-slug>/` and update `MEMORY.md` + `publish-log.md`.
