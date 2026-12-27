---
name: meowtomeal-production-memory
description: >-
  Mandatory persistent memory and production orchestrator for ALL MeowToMeal
  cat videos, Google Flow character consistency, locked voice continuity,
  7-pillar cinematic quality, SEO/AEO/GEO metadata, and Buffer multi-platform
  scheduling across YouTube Shorts, TikTok, and Facebook Reels. Load FIRST on
  every MeowToMeal or cat-video request.
---

# MeowToMeal Persistent Memory & Viral Production Skill

Whenever creating, planning, editing, analyzing, or scheduling ANY **MeowToMeal**
video or social asset, execute this exact loop so character identity, voice,
visual realism, and algorithm performance stay 100% consistent and continuously
improve:

## Step 1: Load & Analyze Memory (ALWAYS DO FIRST)
1. Read `c:\research_automation\brand\meowtomeal\MEMORY.md` in full.
2. Check Section 7 (*Episode Continuity & Analytics Memory Log*) to:
   - Avoid repeating the exact same dish/biome back-to-back.
   - Reuse winning hooks, recurring sidekicks, and proven episode lengths.
   - Increment episode numbering (`EP 1`, `EP 2`, ...) cleanly.

## Step 2: Lock Character, Voice & 7-Pillar Visuals
1. **Character Consistency (Non-Negotiable):**
   - Pass `c:\research_automation\assets\meowtomeal\sheets\01-turnaround-expressions-sheet.png`
     and `c:\research_automation\assets\meowtomeal\sheets\02-activities-action-sheet.png`
     as `image_paths` in Google Flow `flow-ingredients-to-video`.
   - Explicitly specify the **chunky brushed-silver metal link chain necklace
     with bold metallic `$` (DOLLAR SIGN) pendant** (NOT the old circular ring
     loop!), **sage-green eyes**, **chubby cream belly**, **cute white canine
     fangs**, and **4 fingers per paw** in every scene prompt.
2. **Same Voice Across All Videos:**
   - Reuse the exact **Locked Voice Spec** from `MEMORY.md` Section 2 (and
     Google Flow `flow-set-voice` when using native Veo speech).
   - Prioritize crisp **ASMR foley** + minimal universal English exclamations
     (0–5 words) for zero language barrier and global Tier-1 RPM.
3. **7-Pillar Realism & Anti-Glitch:**
   - Append the verbatim **7-Pillar Visual Quality Lock** from `MEMORY.md`
     Section 3 and follow `.agents/skills/cinematic-realism-quality/SKILL.md`.
   - Chain continuous cuts via `scripts/extract_last_frame.py` →
     `flow-frame-to-video`.
   - Assemble via `scripts/assemble_video.py` (unified color grade, `-14 LUFS`,
     `qa_frames/` inspection) and add Whisper captions via
     `scripts/whisper_captions.py` or HyperFrames.

## Step 3: SEO + AEO + GEO + Regional Audience Packaging
Run all 4 skills side-by-side from the same finished MP4 (9:16 Short OR 16:9 2K Long-Form) and save to `episodes/<ep-slug>/metadata.json`:
1. **Geo-Targeting (USA Tier-1 Primary + South Asia)** → `.agents/skills/audience-geo-targeting/SKILL.md`
2. **YouTube (Shorts + Long-Form `Film & Animation`, `categoryId: "1"`, `en-US`, 13+ General Audience Disclaimer)** → `.agents/skills/youtube-shorts/SKILL.md`
3. **TikTok** → `.agents/skills/tiktok-viral-research/SKILL.md`
4. **Facebook Reels** → `.agents/skills/facebook-reels/SKILL.md`
5. Apply **SEO + AEO + GEO** entity consistency (`MeowToMeal`, exact
   subject-action-outcome phrasing, `3D Animated Cartoon` search anchors, episode
   series numbering).
6. If cross-promoting via personal Facebook/TikTok accounts, strictly enforce
   the **Originality Guardrails** in `MEMORY.md` Section 5 (native share on FB;
   distinct hook/cut on secondary TikTok — never identical re-uploads).

## Step 4: Buffer Upload & Approval-Gated Scheduling
1. Call `buffer` → `get_account` and `list_channels` (never guess channel IDs).
2. Upload the finished 9:16 H.264 MP4 (<100 MB) via `upload_client_file` /
   `upload_asset`.
3. Present a clean preview of all platform titles, captions, tags/hashtags, and
   scheduled `Asia/Karachi` / optimal global time slots for user confirmation
   before calling `create_post`.

## Step 5: Update Memory (MANDATORY AFTER EVERY RUN)
After finishing an episode or reviewing Buffer/YouTube/TikTok analytics:
1. Append a new row to Section 7 of `brand/meowtomeal/MEMORY.md` with episode
   details, Buffer post IDs, and performance learnings.
2. Update `schedules/publish-log.md`.
