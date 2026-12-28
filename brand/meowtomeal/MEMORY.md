# MeowToMeal — Permanent Character, Voice, Brand & Algorithm Memory

> **READ & UPDATE RULE:** Read this file at the start of EVERY MeowToMeal video,
> thumbnail, research, or Buffer scheduling session. After creating an episode
> or reviewing analytics, append the new episode & learnings to Section 7 so
> continuity, character likeness, voice, and algorithm performance compound over
> time.

---

## 1. Canonical Hero Character Identity Lock ("Boss Ginger" / MeowToMeal Cat)

* **Google Flow Project Reference:** `https://flow.google.com/project/466faacd-ad1e-4fcd-964b-96c16a3eb81c`
* **Original Source Image:** `c:\research_automation\assets\meowtomeal\source-reference.png`
* **Master Turnaround & Expressions Sheet (`$` Chain):** `c:\research_automation\assets\meowtomeal\sheets\01-turnaround-expressions-sheet.png`
* **All-Content Activities & Action Pose Sheet (`$` Chain):** `c:\research_automation\assets\meowtomeal\sheets\02-activities-action-sheet.png`

### Non-Negotiable Visual DNA (NEVER Drift From These Traits)
1. **Body & Silhouette:** Plump, chubby bipedal 3D animated orange ginger tabby cat, wide fluffy cheeks, big soft cream-beige belly, sturdy chubby arms, 4 fingers per paw, thick striped orange tail, short rounded ears with peach-pink inner ears and fine white ear tufts.
2. **Fur & Markings:** Vibrant tangerine-orange plush fur with darker burnt-orange tabby forehead "M" stripes, warm cream belly, crisp white whiskers, ultra-detailed PBR individual fur strands.
3. **Face & Expression Signature:** Large bright **sage-green eyes** with crisp specular catchlights, tiny pink triangular nose, wide mischievous happy grin showing **two cute small white canine fangs** and pink tongue.
4. **MANDATORY TRADEMARK ACCESSORY (Frame-1 Brand Lock — FINALIZED):** **Chunky brushed-silver metal link chain necklace** with a **bold shiny metallic `$` (DOLLAR SIGN) pendant** hanging at the center of his chest (replaces the earlier circular ring loop!). NEVER remove or revert this `$` pendant — it is the #1 visual signature that makes `@meowtomeal` instantly recognizable across thumbnails, avatars, banners, Shorts, and 16:9 Long-Form movies.
5. **All-Content Versatility Rule:** MeowToMeal episodes span ALL hunt/chase/adventure/cooking stories (hunting fish, chasing clever mice, crab battles, cycling to market, rival dog/tiger revenge stories, campfire survival, gourmet kitchen ASMR feasts) across BOTH **9:16 Shorts** AND **16:9 2K Long-Form animated movies (8–12 min)**! Keep branding and character sheets versatile for every topic — never lock visuals strictly to one prey.

---

## 2. Locked Voice & Audio Identity (SAME VOICE IN EVERY VIDEO)

Always preserve the **exact same voice & acoustic fingerprint** across every scene and episode (use Google Flow `flow-set-voice` / `flow-create-character` + repeat this exact Audio Lock in Veo prompts):

* **Locked Voice Spec:**
  `Warm, playful, slightly raspy upbeat baritone-alto cartoon mascot voice (mischievous cheerful energy like a lovable foodie cartoon boss), expressive rhythmic purr-chuckles, enthusiastic short exclamations ("Mmm-meow!", "Aha!", "Whoa!", "Yum!"), crisp vocal clarity, consistent pitch and timbre across all clips.`
* **Global Zero-Language-Barrier Dialogue Rule:**
  * Keep spoken speech to **0–5 easy universal English words per beat** (or expressive non-verbal cat trills, happy hums, shocked gasps, purrs) so viewers in the **US, UK, Europe, Middle East, Japan, Korea, and South Asia** enjoy 100% of every video without translation friction.
  * When an episode uses a spoken hook line for YouTube/TikTok Search indexing, say the exact primary search keyword naturally in the **first 2.5 seconds** (e.g., *"Giant fish feast!"*, *"Campfire crab cooking!"*) so YouTube/TikTok AI speech-to-text indexes the phrase immediately.
* **Mandatory 4-Layer ASMR Sound Stack:**
  1. **Locked Character Voice & Cat Vocals** (`0 dB` peak, consistent voice profile)
  2. **Hyper-Crisp ASMR Cooking & Hunt Foley** (river splash, wood crackle, knife chop on board, hot oil sizzle, golden crispy crunch, bubbling broth — loudest sensory hook!)
  3. **Natural Ambience Bed** (`-24 dB` forest river, rain on leaves, campfire crackle)
  4. **Cozy Playful Score** (`-18 dB` ducked under voice/ASMR; abrupt `music drop` 0.3s before comedy twists or giant catches)
* **Master Loudness Target:** `-14 LUFS`, `48000 Hz` stereo AAC via `scripts/assemble_video.py`.

---

## 3. Mandatory 7-Pillar Visual Quality & Zero-Glitch Lock

Append this verbatim Realism Lock to EVERY Google Flow (Veo) scene prompt:

```text
High-end Pixar and DreamWorks photorealistic 3D animated cinema render, physically based PBR materials (individual fluffy cat fur strands, brushed metallic silver chain reflections, wet river rocks, cast-iron micro-roughness, glossy crispy food glaze); grounded soft contact shadows and deep ambient occlusion; locked episode-wide HDRI lighting rig with warm golden/campfire key light and rich emerald-teal fill; mirror-accurate planar reflections on river water, puddles, and glossy surfaces; gentle volumetric fog, forest sunbeams, and rising cooking steam for depth separation; subtle physically motivated particles (water droplets, floating campfire embers, seasoning dust); unified ACES filmic warm-gold and teal color grading; stable cinema lens, 4 fingers per paw, sharp focus, zero morphing, zero flicker, no in-video text, clean 9:16 vertical 4K composition.
```

### Zero-Glitch Combo-Scene Enforcement
1. Always pass `01-turnaround-expressions-sheet.png` + `02-activities-action-sheet.png` (and/or `source-reference.png`) via `flow-ingredients-to-video`.
2. For continuous action beats, extract Scene N's clean final frame via `scripts/extract_last_frame.py` and pass it into `flow-frame-to-video` for Scene N+1.
3. One clear physical beat per 5–8s clip; define both **start pose** and **settled end pose**.
4. Assemble with `scripts/assemble_video.py` (trims `0.12s` AI warm-up, normalizes FPS/audio, applies ONE unified color grade) + visually verify `qa_frames/`.
5. Generate word-timed safe-zone captions via `scripts/whisper_captions.py` or crisp title overlays via **HyperFrames** (never ask Veo to render text).

---

## 4. Brand Visual Assets (Saved in `assets/meowtomeal/` & Synced to `brand/meowtomeal/`)

| Asset | Master Path | Platform-Exact Export |
| :--- | :--- | :--- |
| **Source Reference** | `assets/meowtomeal/source-reference.png` | — |
| **Turnaround & Expressions Sheet (`$` Chain)** | `assets/meowtomeal/sheets/01-turnaround-expressions-sheet.png` | Flow ingredient reference |
| **All-Content Activity Sheet (`$` Chain)** | `assets/meowtomeal/sheets/02-activities-action-sheet.png` | Flow ingredient reference |
| **Universal Profile Avatar (1:1, `$` Chain)** | `assets/meowtomeal/branding/avatar-universal-1x1.png` | `assets/meowtomeal/exports/avatar-1080x1080.png` (YT, TT, FB) |
| **YouTube Channel Banner (16:9, `$` Chain)** | `assets/meowtomeal/branding/youtube-banner-16x9.png` | `assets/meowtomeal/exports/youtube-banner-2560x1440.png` |
| **Facebook Page Cover Banner (`$` Chain)** | `assets/meowtomeal/branding/facebook-cover-banner.png` | `assets/meowtomeal/exports/facebook-cover-1640x624.png` |

---

## 5. Connected Accounts, Buffer Setup & Dual-Region USA/Asia Strategy

* **Buffer Organization:** `My organization` (`6b2ceffc3f4a97ea2d992cba`)
* **ALL 3 Brand Channels LIVE & Connected in Buffer (Verified Timezones):**
  * **YouTube (PRIMARY USA HIGH-RPM ENGINE):** `MeowToMeal` (`6b30bb53ff36e1dda2f6d3fa`, Channel URL: `https://www.youtube.com/channel/UC0cc610DhcWUC085jEeInpQ`) — **Buffer Timezone: `America/Los_Angeles` (PT)** | Phone verified ✅ | Default language: **`en-US`** ✅ | Shorts Category: **`Pets & Animals` (`categoryId: "15"` — verified from `@meowtube24`'s 65.2M-view hit!)**, Long-Form Category: `Film & Animation` (`1`) or `Pets & Animals` (`15`), `madeForKids: false` (+ 13+ general audience disclaimer!)
    * **Best Daily USA Schedule Slots (in LA Time):** **`1:30 PM PT`** (`13:30:00-08:00` = `4:30 PM EST` / `2:30 AM PKT`) daily + Fri/Sat bonus **`3:30 PM PT`** (`15:30:00-08:00` = `6:30 PM EST`).
  * **Facebook Page (USA & GLOBAL ENGINE):** `Meow to Meal` (`6b30c251ff36e1dda2f711db`) — **Buffer Timezone: `America/Los_Angeles` (PT)** | `Video Creator`
    * **Best Daily USA + Asia Overlap Slot (in LA Time):** **`7:30 AM PT`** (`07:30:00-08:00` = `10:30 AM EST` / `8:30 PM PKT`) daily — hits USA morning Reels peak AND South Asia evening peak at the same time!
  * **TikTok (PAKISTAN / REGIONAL ENGINE):** `meowtomeal` (`6b30bc4fff36e1dda2f6de7a`) — **Buffer Timezone: `Asia/Karachi` (PKT)** | `Display Name: MeowToMeal | 3D Cat Chef & Fun`
    * **Best Daily PKT Schedule Slots (in Karachi Time):** **`8:30 PM PKT`** (`20:30:00+05:00`) daily + Sat/Sun bonus **`11:00 AM PKT`** (`11:00:00+05:00`).
* **Zapier 24/7 Cloud Auto-SEO Engine (LIVE — Zero Manual Work!):**
  * **Connected `MeowToMeal` YouTube Connection ID:** `028c4e7b-9cd4-87d9-af6e-308080b2f057` (`UC0cc610DhcWUC085jEeInpQ`, `@meowtomeal`) — *NOTE: Always pass this connection ID when targeting `MeowToMeal` so it never touches `@desitoonsglobal` (`023d7a4e-4a49-8d3a-98c4-9a209eccc7a7`).*
  * **Published Cloud Workflow:** `MeowToMeal YouTube Auto-SEO Tags & First Comment` (ID: `01a2bb54-5767-7fc6-9802-175b16e48bb2`, `enabled: true`, trigger `New Video in Channel` = `active`, Editor: `https://zapier.com/workflow/01a2bb54-5767-7fc6-9802-175b16e48bb2`).
  * **What it does automatically in the cloud (even when PC is off):** Within minutes of Buffer publishing any `MeowToMeal` YouTube Short/video as `Public`, Zapier automatically injects all **15 researched USA SEO tags** (matched for EP 1, EP 2, EP 3, plus a universal MeowToMeal USA fallback for EP 4+), sets `defaultLanguage: "en-US"` & `defaultAudioLanguage: "en-US"`, and posts the opening engagement comment on the video. *(When creating EP 4+, optionally update the workflow's `EPISODE_SEO_PACKS` map or let the universal pack apply.)*
* **Mandatory Live-Research-First Loop:** Before EVERY video, run live US YouTube Autocomplete (`scripts/youtube_autocomplete.py`) + Zapier YouTube `find_video` (`region_code: US`) + HasData TikTok + Buffer `get_aggregated_post_metrics` so every episode compounds performance day over day.
* **Target Market Priority (via `.agents/skills/audience-geo-targeting/SKILL.md`):**
  * **Primary:** **USA / UK / Canada / Australia / Global English (`target: usa`)** for maximum Tier-1 AdSense RPM (especially 8–12 min 16:9 Long-Form YouTube movies modeled on `Mama Toons`'s 32.55M-view `en-US` formula + `CoComelon` pacing!).
  * **Secondary:** **South Asia & Global Asia (`target: both`)** via universal visual storytelling + crisp ASMR foley.
  * **Peak USA Schedule Windows (in PKT):** YouTube Shorts `2:00 AM–5:00 AM PKT` (4–7 PM EST), Facebook Reels `6:00 PM–10:00 PM PKT` (8 AM–12 PM EST — also hits South Asia evening!), TikTok `4:00 AM–9:00 AM PKT` (6–11 PM EST).
* **Important Platform Boundary:** Buffer MCP publishes/schedules **Posts, Reels, Shorts & Long-Form Videos** (`create_post`, `upload_client_file`) — it does **not** edit channel avatars, banners, bios, or YouTube Studio settings. Profile branding images & channel descriptions are uploaded once directly in YouTube Studio, TikTok Edit Profile, and Facebook Page Settings.
* **Personal TikTok / Facebook Cross-Amplification Rules (Avoid Duplicate Penalties!):**
  1. **Facebook Personal Profile:** Share the official `Meow to Meal` Page Reel natively (never re-upload the identical MP4).
  2. **Secondary / Personal TikTok Account:** Post only distinct variants (alternate opening 2s hook / behind-the-scenes cut) staggered by 12–24 hours.

---

## 6. Algorithm-Cracking SEO + AEO + GEO Framework (2026)

Every episode MUST be packaged using **all three discovery layers**:

1. **SEO (Platform Search Discovery):**
   * **YouTube Shorts** (`youtube-shorts` skill): Primary keyword in first 3–5 words of `<60 char` title + first 125 chars of description + 5–15 ordered tags (`<500 chars`) + 3–5 bottom hashtags + Whisper SRT/burned captions.
   * **TikTok** (`tiktok-viral-research` skill): Primary keyword in Frame-1 on-screen text (0–3s), spoken audio (if speaking), Line-1 caption, and 4–5 researched niche hashtags (`#catchef #catcooking #orangecat #catfishing #asmrcooking`).
   * **Facebook Reels** (`facebook-reels` skill): Clean conversational Line-1 topic hook (no ALL CAPS, no engagement bait), genuine share/conversation prompt, 1–3 high-relevance niche hashtags (zero `#fyp`/`#viral`), native MP4 upload (`metadata.facebook.type = "reel"`).
2. **AEO (Answer Engine & AI Search Discovery):**
   * Use crystal-clear **Subject + Action + Sensory Outcome** phrasing in titles, captions, and transcripts (e.g., *"Orange cat catches giant river salmon and grills crispy campfire feast ASMR"*). YouTube AI Search, TikTok Search Insights, Meta AI, and Google Video Carousels extract structured subject-action entities directly from titles, descriptions, and Whisper transcripts.
3. **GEO (Generative Engine & Brand Entity Optimization):**
   * Consistently pair the brand entity **`MeowToMeal`** with signature attributes (**orange cat chef**, **silver chain cat**, **wild hunt to cozy meal**, **4K ASMR cooking**, **`EP 1`, `EP 2`...**) across YouTube Channel About, TikTok Bio, Facebook Intro, video descriptions, and series playlists. Consistent cross-platform entity signals train recommendation models & AI search engines to recognize `@meowtomeal` as the authoritative source for cinematic Hunt-to-Meal cat videos.
4. **Retention & Share-Velocity Engine (The 5-Beat MeowToMeal Arc):**
   * `0:00–0:02.5` **Mid-Action Visual Hook** (giant splash, flame burst, crab pinch — >75% Stayed-to-Watch)
   * `0:02.5–0:10` **Physical Comedy Hunt/Activity** (cycling, fishing tug-of-war, dodging prey)
   * `0:10–0:24` **High-Sensory ASMR Prep & Sizzle** (2–3s rhythmic cuts, steam, embers, crisp crunch)
   * `0:24–0:32` **Mouthwatering Feast Reveal & Happy Bite** (drives Saves & Messenger/WhatsApp Shares)
   * `0:32–0:36` **Comedy Twist + Seamless Loop back to Frame 1** (>100% Average % Viewed!)

---

## 7. Episode Continuity & Analytics Memory Log (Auto-Updated)

| EP # | Date | Episode Slug | Activity / Biome | Prey / Dish | Recurring Sidekicks / Props | Buffer Post IDs (YT / TT / FB) | 48h Performance & Key Learning |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| *00* | *2026-12-27* | *brand-foundation* | *Character Bible & Branding* | *Signature Dollar-Sign (`$`) Orange Cat* | *Chunky `$` silver chain, cast-iron skillet, bamboo rod* | *Setup complete* | *Baseline brand identity, `$` chain lock & 7-pillar pipeline initialized* |
| **01** | **2026-12-27** | `ep01-giant-river-fish-feast` | Misty Golden-Hour Pine Forest River & Campfire | Giant River Salmon → Crispy Campfire Feast | Bamboo fishing rod, cast-iron skillet, `$` silver chain | **Scheduled Mon Dec 28:** YT `6b30f2dbd030968943786f56` (`1:30 PM PT`, **Public** + Auto-SEO) · FB `6b30f2dbe1a66c0620b79060` (`7:30 AM PT`, Reel) · TT `6b30f2dccd21efd26284c52c` (`8:30 PM PKT`) | Asset `6b30ed378ecc7cccc5612217` (1080×1920 30fps, 31.3s, `-14 LUFS`, `thumbnailOffset=1350ms`); upgraded with `@meowtube24` `Pets & Animals (15)` + `"Ginger Cat"` primary hook + 24/7 Zapier Auto-Tags & Comment! |
| **02** | **2026-12-27** | `ep02-ginger-cat-saves-kitten-feast` | Rainy Woodland Path → Warm Cottage Hearth | Golden Campfire Fish & Carrot Soup | **Recurring Sidekick #1: Tiny fluffy gray-and-white kitten (red checkered towel)**, leaf umbrella, cast-iron pot | **Scheduled Tue Dec 29:** YT `6b312fa53e18cd5004bd1cc7` (`1:30 PM PT`, **Public** + Auto-SEO) · FB `6b312fa5099bea9d03131558` (`7:30 AM PT`, Reel) · TT `6b312fa60bfafb393b8f3573` (`8:30 PM PKT`) | Asset `6b312ca1a4282a85cc79e6fc` (1080×1920 30fps, 31.3s, `-14 LUFS`, `thumbnailOffset=1500ms`); merges `@meowtube24` 65.2M heartwarming story + `xFzLKMJwY3M` 355M wholesome cat tale + Lalafun food sharing + 24/7 Zapier Auto-Tags & Comment! |
| **03** | **2026-12-27** | `ep03-ginger-cat-vs-mouse-kitchen` | Sunlit Rustic Village Kitchen | Bubbly Golden Melted Cheese Toast | **Recurring Rival #2: Cheeky brown cartoon mouse**, cast-iron skillet, copper pots, flour sack | **Scheduled Wed Dec 30:** YT `6b31366abecfa98201848305` (`1:30 PM PT`, **Public** + Auto-SEO) · FB `6b31366ebecfa98201848339` (`7:30 AM PT`, Reel) · TT `6b3136717b4f623d927e4077` (`8:30 PM PKT`) | Asset `6b313313c92a1dcc33208efb` (1080×1920 30fps, 31.3s, `-14 LUFS`, `thumbnailOffset=1400ms`); live #1 US Autocomplete `cat and mouse cartoon short` + slapstick chase + aroma trap + seamless chase loop + 24/7 Zapier Auto-Tags & Comment! |
