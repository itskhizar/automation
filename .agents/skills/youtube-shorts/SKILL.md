---
name: youtube-shorts
description: >-
  YouTube SEO, search keyword optimization, metadata drafting (title,
  description, tags, hashtags), and viral retention playbook for YouTube Shorts
  and videos. Use when preparing YouTube content or scheduling via Buffer.
---

# YouTube SEO & Viral Publishing Playbook

When preparing any video for YouTube, generate the following assets in order:

## 1. Keyword Strategy
- Select **1 primary keyword** (high search intent, exact phrase a viewer would type).
- Select **2–3 secondary/long-tail keywords** (from YouTube Search autocomplete, Zapier YouTube `Find Video`, or trending queries).
- Confirm the primary keyword appears in the **first seconds of the spoken script / Whisper captions**.

## 2. Title (Under 60 Characters Preferred, 100 Max)
- Front-load the **primary keyword** in the first 3–5 words.
- Combine with a clear payoff, curiosity hook, episode number (`EP 1`), or year (`2026`).
- Avoid clickbait that doesn't match the opening scene (protects "stayed to watch" and retention).

## 3. Description (First 125–150 Characters Critical)
- **Line 1:** Natural summary repeating the primary keyword and viewer payoff.
- **Lines 2–3:** Extra context with secondary keywords + a brief CTA (comment/subscribe/related video).
- **Bottom:** 3–5 relevant hashtags (1–2 niche + 1–2 topic; `#Shorts` optional). Never add keyword lists or exceed 60 hashtags.

## 4. Tags (5–15 Focused Tags, Under 500 Chars Total)
Order from most specific to broadest:
1. Exact primary keyword
2. 2–3 close variations, synonyms, or common misspellings
3. 3–5 long-tail question/search phrases
4. 1–2 broad niche/category tags

## 5. Viral & Retention Check (Before Export)
- Verify the **first 2 seconds** establish the topic visually (works with sound off).
- Ensure pacing cuts dead air and loops cleanly at the end if Short-form.
- Confirm Whisper captions are burned in or exported cleanly.

## 6. Buffer MCP Handoff
Pass these exact fields to Buffer's `create_post` tool after uploading the FFmpeg H.264 MP4 (<100 MB) via `upload_client_file`:
- **Asset:** Uploaded local video file
- **Text/Description:** Drafted YouTube description + 3–5 hashtags
- **`metadata.youtube.title`:** Drafted SEO title
- **`metadata.youtube.category`:** Matching YouTube category ID
- **Note:** Tags and pinned comments aren't always settable via basic third-party scheduling fields—always output the tag list and pinned comment separately in `episodes/<slug>/metadata.json` so they can be pasted in YouTube Studio if needed.
