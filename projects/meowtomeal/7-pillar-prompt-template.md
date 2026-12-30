# 7-Pillar Realistic Video Prompt & Scene Template

Use this template for every episode (`episodes/<slug>/storyboard.md`) so every
Google Flow (Veo) scene and Three.js / HyperFrames render looks photorealistic,
glitch-free, and visually unified from the first frame to the last.

---

## 1. Episode Environment & Style Bible (Lock Once, Repeat in Every Scene)

```text
[LOCATION]: <Exact setting — e.g., luxury wet cobblestone night street with neon reflections / sunlit marble kitchen studio>
[HDRI LIGHTING]: <Exact time of day + sky dome + key light direction + warm/cool fill + rim separation>
[PBR MATERIALS]: <Exact physical surfaces — e.g., micro-rough brushed steel, damp stone with specular falloff, woven matte cotton, natural skin subsurface scattering>
[SOFT SHADOWS]: <Grounded contact shadows under feet/objects, soft penumbra, crisp ambient occlusion in crevices>
[PLANAR REFLECTION]: <Exact reflective surface — e.g., rain-slicked asphalt / polished marble floor / calm puddle with subtle grazing-angle reflection>
[VOLUMETRIC FOG]: <Subtle atmospheric haze + soft volumetric light shafts separating foreground from background>
[PARTICLE SYSTEM]: <Controlled subtle floating dust motes / rising steam / drifting embers — low noise density>
[COLOR GRADING]: <Unified ACES filmic look — e.g., warm golden highlights, deep slate shadows, natural contrast, Kodak Vision3 500T roll-off>
```

---

## 2. Scene Prompt Formula (5–8s Beats, Zero Glitch)

```text
[SHOT & CAMERA]: <e.g., Smooth slow dolly-in medium close-up, steady gimbal, 35mm cinema lens, shallow depth of field>
[START POSE → SINGLE ACTION → END POSE]: <Describe exact starting pose, ONE clean physical beat, and exact settled ending pose>
[EXPRESSION & AUDIO CUE]: <Clear facial emotion + optional 4–7 word line + natural SFX>
[STYLE LOCK]: <Paste Episode Environment & Style Bible verbatim; end with: sharp focus, stable geometry, natural physics, zero morphing, zero flicker, clean 9:16 vertical 4K render, no on-screen text>
```

---

## 3. Anti-Glitch Combo-Scene Checklist

- [ ] Reference sheets attached via `flow-ingredients-to-video` for recurring characters/objects
- [ ] Direct scene continuations chained via `scripts/extract_last_frame.py` → `flow-frame-to-video`
- [ ] Zero text/captions requested inside AI video (added cleanly via Whisper + FFmpeg or HyperFrames)
- [ ] Stitched via `scripts/assemble_video.py` (trims `0.12s` warm-up, normalizes FPS/audio, applies ONE unified color grade + `-14 LUFS`)
- [ ] All `qa_frames/scene*_*.jpg` visually checked before scheduling
