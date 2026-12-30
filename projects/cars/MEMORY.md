# Cars Studio — Automotive Video & CarTok Production Memory

> **READ & UPDATE RULE:** Read this file before creating ANY car video, light-show edit, rolling shot, or CarTok SEO research. Keep every vehicle in its own subfolder under `projects/cars/vehicles/<vehicle-slug>/`.

---

## 1. Studio Standards (Zero-AI-Look & Zero-Copyright Rules)

1. **Real-Vehicle Identity Preservation (Non-Negotiable):**
   - Never use AI video generation (Veo) on real customer/owner cars where license plates, badges, decals, or alloy wheels could morph or melt.
   - Use **photorealistic static plate compositing** (preserving exact plate numbers, stickers, badges, wheels, and background road) + **deterministic 30fps physics-based VFX** (`scripts/render_corolla_lights.py` / FFmpeg / HyperFrames / Three.js) for beat-synced lights, reflections, and camera motion.
2. **Real-Camera Authenticity (Avoid TikTok "AI-Generated" Flag):**
   - Apply real incandescent/halogen bulb warm-up & decay inertia, steep diagonal smartphone night-lens flare streaks, asphalt-textured planar reflections, subtle organic handheld phone breathing motion (`±3px`), and fine twilight ISO grain.
   - Always strip all file metadata (`-map_metadata -1`), encode clean H.264 High `yuv420p` (`~15–25 MB`, `-14 LUFS`, `48 kHz`), and advise the user to leave TikTok's "AI-generated content" toggle OFF for real-car lighting/color VFX edits.
3. **3-Master Zero-Copyright Delivery Standard:**
   For every beat-synced car edit, deliver 3 ready-to-upload 1080p MP4 masters:
   - `*_COPYRIGHT_FREE_Original_Beat_1080p.mp4` — 100% original synthesized dark-phonk / 808 beat locked to exact flash frames (`scripts/synth_car_lights_beat.py`) — safe on TikTok, Reels, Facebook & YouTube Shorts.
   - `*_Silent_For_TikTok_AddSound_1080p.mp4` — Silent frame-locked master for TikTok's native **"Add Sound"** workflow (zero copyright strikes + enters trending sound discovery feed!).
   - `*_Synced_Reference_Audio_1080p.mp4` — Clean trimmed reference-audio preview master.
4. **Publishing Mode:** **100% Manual Native Uploads Only** (deliver copy-paste viral CarTok/Reels/Shorts captions, 5 focused hashtags, and best PKT/global posting times).

---

## 2. Registered Vehicles (`projects/cars/vehicles/`)

| Vehicle Slug | Car Model & Identity | Folder | Completed Masters |
| :--- | :--- | :--- | :--- |
| **`corolla-b1226`** | White **1988–1991 Toyota Corolla SE Saloon (AE91)** · Black plate **`KPK B 1226 PESHAWAR`** · White Markhor horn decal on tinted rear glass · Black whip antenna · 5-spoke silver alloys · Sunset tree-lined avenue road | `projects/cars/vehicles/corolla-b1226/` | 3 × 1080p 30fps `23.17s` dusk beat-synced light show masters (2026-12-28) |

---

## 3. CarTok SEO & Viral Playbook Reference

- **Latest Research:** `projects/cars/research/corolla-b1226-lights-edit-2026-12-28.md` (audited `@ibrahimtanoli41` + top 372.5K-play Corolla light edits).
- **Winning 5-Hashtag Formula:** `#toyotacorolla #corolla #caredit #pakistancars #carsoftiktok` (or `#ae91` for enthusiast saves).
- **Best Pakistan Posting Window:** **`8:30 PM – 9:30 PM PKT`** daily (and **Fri/Sat `11:00 PM PKT`** late-night CarTok peak).
