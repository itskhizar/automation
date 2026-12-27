---
name: facebook-reels
description: >-
  Facebook Reels SEO, keyword optimization, caption and hashtag drafting, and
  viral retention playbook. Use when preparing Facebook Reels content or
  scheduling via Buffer.
---

# Facebook Reels SEO & Viral Publishing Playbook

When preparing any video for Facebook Reels, generate the following assets in order:

## 1. Keyword & Topic Strategy
- Pick **1 primary topic keyword** matching your Page's core niche (supports Facebook's "Your algorithm" topic matching and search).
- Pick **1–2 secondary context phrases** viewers would naturally search or talk about.
- Ensure the Reel delivers clear, original value worth **saving or sharing via Messenger/WhatsApp**.

## 2. Caption / Description (Under 500 Characters Preferred)
- **Line 1 (Scroll-Stop Hook):** Lead with the primary keyword, payoff, or audience callout. No ALL CAPS, no clickbait.
- **Line 2 (Context & Shareability):** 1 short conversational sentence explaining why it matters (or a clean takeaway).
- **Line 3 (Conversation Prompt):** Optional genuine question that invites thoughtful comments—never engagement bait (no "Comment YES", "Like if you agree", or "Watch till the END").
- **No external links** in the caption body unless explicitly requested.

## 3. Hashtags (1–3 Relevant Tags, Max 5)
Place cleanly at the end of the caption:
1. 1–2 specific niche/topic hashtags
2. 1 broader category hashtag
- Never use generic filler (`#viral`, `#fyp`, `#reels`, `#explore`) or unrelated hashtag blocks.

## 4. Viral & Retention Check (Before Export)
- Confirm the **first 3 seconds** establish the topic visually and work with sound off.
- Check that pacing trims dead air to maximize **completion rate** and smooth replay/looping.
- Verify **Whisper** captions are cleanly burned in and audio is normalized (`-14 LUFS`).
- Confirm original visuals/narration (no unoriginal repost markers or watermarks).

## 5. Buffer MCP Handoff
Pass these exact fields to Buffer's `create_post` tool after uploading the FFmpeg H.264 MP4 (<100 MB) via `upload_client_file`:
- **Asset:** Uploaded native local video file (9:16 MP4)
- **Text:** Drafted Facebook caption + 1–3 hashtags
- **`metadata.facebook.type`:** `"reel"`
- **Post-Publish Note:** Reply promptly to early comments in the first few hours after posting to boost distribution.
