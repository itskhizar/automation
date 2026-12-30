# Reverse Engineer Any Style (REAS) — Distilled Prompt Vault (Videos 1, 2 & 3)

Use these exact studio-grade prompts inside Antigravity whenever cloning any viral 3D/2.5D animation style in pure code (Three.js / HyperFrames / GSAP / Canvas).

---

## Prompt A — Build a Reusable Style Bible (`STYLE_BIBLE.md` + `SKILL.md`) from Any Reference Video
```text
Study the reference video(s) below frame by frame using `yt-dlp`, `watch`, and `rea-video` (study the full Short or the first 5 minutes of a Long-Form video; inspect contact sheets and key beat frames—do not guess or skip).

Reference URL(s): [PASTE 1-3 YOUTUBE LINKS]

Document a complete, reusable Style Bible saved to `projects/faceless-studio/styles/<style-slug>/STYLE_BIBLE.md` covering:
1. Visual medium (2D, 2.5D painted parallax, 3D PBR, cel-shaded 3D, noir, voxel, claymation)
2. Character anatomy, proportions, head construction, line weight & facial expressions
3. Character rigging, joint articulation & multi-angle views (front, 3/4, profile, rear)
4. Exact hex color palette, lighting rig, shadows & atmospheric depth/fog
5. Environment textures, props & architectural detail level
6. Camera choreography (angles, framing, push-ins, whip zooms, parallax)
7. Animation timing, anticipation, impact frames, motion streaks & particle effects
8. Scripting formula (0–3s/0–30s hook, open loops, pacing, payoff) & typography/caption style
9. What this style NEVER does (anti-patterns)

Include the exact reference URLs and create a reusable code-template plan (Three.js / HyperFrames / GSAP). Report what you learned and wait for my topic and duration.
```

---

## Prompt B — Generate an Original Code-Driven Video + 10-Category Visual Critique
```text
Using `projects/faceless-studio/styles/<style-slug>/STYLE_BIBLE.md` and all workspace skills (`faceless-style-cloner`, `threejs-*`, `hyperframes`, `gsap-timeline`, `shot-director`, `cinematic-realism-quality`, `sound-effects`, `webapp-testing`, `plan-critique`):

Topic: [YOUR TOPIC]
Format: [9:16 1080x1920 Shorts (45-58s) OR 16:9 1920x1080 Long-Form (8-12 min)]
Target Audience: USA English (high CTR & retention)

Execution rules:
1. Start directly in a visual + narrative hook (zero generic intro).
2. Generate crisp US neural narration + exact millisecond word timestamps via `scripts/generate_voiceover.py` (`en-US-AndrewNeural` or `en-US-BrianNeural`), synced tightly to every scene beat and caption.
3. Build everything in clean, deterministic, editable code (Three.js / HyperFrames / GSAP / Canvas) with real character views, lighting, shadows, SFX, and camera motion—no static slideshows or generic placeholders.
4. Verify zero console/WebGL errors via `webapp-testing`.
5. Run an independent 10-Category Visual Critique comparing rendered beat frames side-by-side against the reference frames:
   (1) Character accuracy, (2) Animation fluidity, (3) Facial expressions, (4) Environment detail, (5) Textures & shading, (6) Camera composition, (7) Motion timing, (8) Lighting & VFX, (9) Storytelling & hook, (10) Overall stylistic fidelity.
   Fix every category scoring below 8/10 before exporting the final -14 LUFS H.264 MP4 + high-CTR thumbnail + complete manual-upload YouTube SEO/Tags/Comment pack.
```
