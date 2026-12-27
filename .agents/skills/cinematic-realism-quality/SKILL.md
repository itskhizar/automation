---
name: cinematic-realism-quality
description: >-
  Enforce studio-grade photorealistic / high-end 3D video quality and zero-glitch
  scene continuity across Google Flow (Veo), Three.js, HyperFrames, and FFmpeg.
  Applies the 7 mandatory visual pillars — PBR materials, soft shadows, HDRI
  lighting, planar reflections, volumetric fog, particle systems, and unified
  color grading — plus anti-glitch combo-scene chaining and QA checks.
---

# Cinematic Realism, 7-Pillar Visual Quality & Anti-Glitch Skill

Use this skill whenever generating AI video scenes (Google Flow / Veo),
building 3D motion-graphics scenes (Three.js / HyperFrames), or assembling
multi-scene combo videos (FFmpeg). Every generated or rendered video MUST obey
all **7 Visual Realism Pillars** and the **Zero-Glitch Combo-Scene Protocol**
below so every clip looks cohesive, realistic, complete, and artifact-free.

---

## 1. The 7 Mandatory Visual Quality Pillars

Apply all 7 pillars consistently across **both** AI video prompts (Google Flow /
Veo) and programmatic 3D renders (Three.js / HyperFrames):

| # | Pillar | Google Flow (Veo) Prompt Spec | Three.js / HyperFrames Code Spec |
| :-: | :--- | :--- | :--- |
| **1** | **PBR Materials** | Specify real surface response: micro-roughness, brushed metal specular sheen, matte woven fabric, subsurface scattering on skin/foliage, damp stone, subtle clearcoat. Never use vague words like "nice texture." | Use `MeshStandardMaterial` or `MeshPhysicalMaterial` with calibrated `roughness`, `metalness`, `normalMap`, `roughnessMap`, `clearcoat`, and `envMapIntensity`. |
| **2** | **Soft Shadows** | Require grounded contact shadows under every object/foot, soft diffused penumbra edges, and rich ambient occlusion in crevices so subjects never look pasted or floating. | Enable `renderer.shadowMap.enabled = true`, `THREE.PCFSoftShadowMap`, `2048x2048` shadow maps, tuned `shadow.bias` (`-0.0004`) and `shadow.normalBias` (`0.02`) to eliminate shadow acne/flicker. |
| **3** | **HDRI Lighting** | Lock ONE episode-wide global HDRI lighting rig (exact time of day, sky dome temperature, key light direction, soft fill, subtle rim separation, natural bounce light) and repeat it verbatim in every scene. | Load `.hdr`/`.exr` via `RGBELoader` + `PMREMGenerator` into `scene.environment`, paired with a matched key `DirectionalLight` aligned to the HDRI sun/brightest hotspot. |
| **4** | **Planar Reflection** | Include physically grounded specular/planar reflections on wet floors, polished marble, glass, calm water, or glossy counters with natural grazing-angle Fresnel falloff and zero warping. | Use `Reflector` (`three/addons/objects/Reflector.js`) or `MeshReflectorMaterial` with matching camera aspect, `clipBias: 0.003`, and subtle roughness blur to avoid z-fighting. |
| **5** | **Volumetric Fog** | Add subtle volumetric light shafts (god rays) and depth-layered atmospheric haze separating foreground subjects from distant backgrounds while keeping foreground contrast crisp. | Combine `THREE.FogExp2` with custom volumetric light-shaft cones/raymarch shaders using additive blending and soft depth fade. |
| **6** | **Particle System** | Motivate subtle ambient particles in the air (floating dust motes in light beams, rising steam/smoke wisps, soft embers, gentle rain/petals) at controlled density so compression stays clean. | Build GPU-friendly `THREE.Points` or `InstancedMesh` particles with soft radial alpha sprites, smooth sinusoidal/curl motion, and `depthWrite: false`. |
| **7** | **Color Grading** | Lock ONE filmic color palette across all scenes (e.g., balanced warm highlights, deep neutral/cool shadows, true skin tones, Kodak/ARRI filmic roll-off). Never shift color temperature between cuts. | Set `renderer.toneMapping = THREE.ACESFilmicToneMapping`, `toneMappingExposure = 1.0–1.15`, `outputColorSpace = THREE.SRGBColorSpace`, and apply unified post-process + FFmpeg color grading. |

---

## 2. Master Google Flow (Veo) Realism Style-Lock Block

Append this locked master style block (adapted to your episode's exact location
and palette) to **every** scene prompt in a combo sequence so lighting, textures,
and color never drift between shots:

```text
Cinematic photorealistic 3D film render, physically based PBR materials with realistic micro-roughness, subsurface scattering, and natural specular sheen; global HDRI environment lighting with soft diffused key light from [DIRECTION] and warm bounce light; grounded soft contact shadows and subtle ambient occlusion; physically accurate planar reflections on [WET FLOOR / MARBLE / GLASS / WATER]; gentle volumetric fog with soft atmospheric light shafts for depth separation; subtle floating [DUST MOTES / STEAM / EMBERS] particle atmosphere; unified ACES filmic color grading with natural contrast and rich shadow detail; stable cinema camera movement, sharp focus, zero morphing, zero flicker, clean 9:16 vertical 4K composition.
```

---

## 3. Zero-Glitch & Complete Combo-Scene Continuity Protocol

AI video glitches happen when scenes have conflicting lighting, rushed motion,
or harsh cuts. Enforce these rules on every multi-scene production:

### A. Before Generation (Prompt & Shot Design)
1. **Single Environment Bible**: Write ONE locked location + HDRI lighting +
   color-grade anchor at the top of `episodes/<slug>/storyboard.md` and copy it
   into every scene prompt verbatim.
2. **One Clear Action Per Clip (5–8 seconds)**: Split complex sequences into
   separate 5–8s beats. Overpacking 3+ rapid actions into one clip causes limb
   morphing, face warping, and broken physics.
3. **No Text Inside AI Video**: Never ask Google Flow / Veo to render crisp
   titles, captions, or UI overlays (AI text warps). Always overlay typography,
   motion graphics, and animated captions via **HyperFrames** or **FFmpeg +
   Whisper**.
4. **Camera & Subject Stability**: Use deliberate camera verbs (`slow dolly-in`,
   `steady tracking shot`, `locked medium close-up`, `smooth crane rise`). Avoid
   chaotic whip-pans or extreme fast spins.

### B. Seamless Scene-to-Scene Combo Chaining
1. **Character/Asset Reference Lock**: Pass consistent reference sheet(s) via
   `flow-ingredients-to-video` across every scene where the character/object
   appears.
2. **Last-Frame Continuation (`flow-frame-to-video`)**: When Scene N+1 continues
   directly from Scene N, extract the cleanest ending frame from Scene N using
   FFmpeg and pass it as the starting frame of Scene N+1:
   ```powershell
   ffmpeg -y -sseof -0.15 -i scene01.mp4 -frames:v 1 -q:v 1 scene01_lastframe.png
   ```
3. **Complete Action Endpoints**: Never end a clip mid-blink, mid-jump, or
   mid-syllable. Always describe both the **start pose** and the **settled end
   pose** in every scene prompt so the combo sequence feels complete.

### C. Post-Generation Glitch Audit & Uniform Finishing (FFmpeg)
Before publishing any combo video, run the automated finishing pipeline
(`scripts/assemble_video.py`):
1. **Trim AI Warm-Up/Tail Artifacts**: Trim `0.10s–0.15s` from clip starts/ends
   where diffusion models sometimes settle or morph.
2. **Uniform Video/Audio Normalization**: Convert every clip to identical
   `1080x1920`, `30fps` (or `60fps`), `libx264`, `yuv420p`, `aac 48000Hz` stereo
   before stitching so timestamps never stutter or desync.
3. **Unified Color Grade Pass**: Apply ONE consistent FFmpeg color-grading chain
   across the stitched master (or optional `.cube` 3D LUT) so minor brightness/
   tint drift between clips disappears completely:
   ```text
   eq=contrast=1.06:brightness=0.01:saturation=1.08,colorbalance=rs=-0.02:gs=0.0:bs=0.03:rh=0.03:gh=0.01:bh=-0.02,unsharp=5:5:0.45:5:5:0.0
   ```
4. **Click-Free Audio Continuity**: Apply micro audio fades (`afade` /
   `acrossfade=d=0.05`) at clip boundaries and master loudness normalization to
   `-14 LUFS` (`loudnorm=I=-14:TP=-1.5:LRA=11`).
5. **Frame Inspection Gate**: Export contact-sheet / start-mid-end frames of
   each clip and visually verify there are no extra limbs, melting faces,
   floating shadows, or broken transitions before scheduling to Buffer.
