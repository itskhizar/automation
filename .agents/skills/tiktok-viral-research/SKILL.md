---
name: tiktok-viral-research
description: >-
  Research viral TikTok videos, trending topics, SEO keywords, hashtags, creator
  benchmarks, transcripts, and audience comments using the HasData TikTok MCP
  server, then generate ready-to-film video concepts and script outlines. Use
  whenever the user asks to research a TikTok niche, find viral content ideas,
  extract TikTok keywords/tags/hooks, analyze competitor accounts, or write a
  TikTok video script based on what is currently ranking.
---

# TikTok Viral Content Research & Script Workflow

Use the `tiktok-research` MCP server (HasData TikTok MCP) to pull live public
TikTok data, uncover what is actively breaking out in a niche, and turn those
findings into SEO-optimized video ideas and shooting scripts.

## Available MCP Tools (Read-Only, 10 Credits per Call)

1. `hasdata_tiktok_discover_getTikTokDiscover` (`keyword`, optional `country`, `nextPageToken`)
   - Returns ~30 videos on TikTok's Discover page for a keyword, including
     `categories`, `subtitles` availability, engagement stats (`plays`, `likes`,
     `comments`, `shares`, `collects`), and author follower counts.
   - **Check `videos` key**: if TikTok has no Discover page for that phrase, the
     response returns an `error` string instead of `videos`. Fall back to
     `hasdata_tiktok_search_getTikTokSearch`.
2. `hasdata_tiktok_search_getTikTokSearch` (`keyword`, `type`: `"video"` or `"user"`, optional `nextPageToken`)
   - Keyword search across TikTok videos or creators.
3. `hasdata_tiktok_transcript_getTikTokTranscript` (`videoId` or `url`, optional `language`)
   - Returns timed caption segments (`startMs`, `endMs`, `text`) and full text,
     plus the `post` metadata. Keep `videoId` as a string (64-bit integer).
4. `hasdata_tiktok_comments_getTikTokComments` (`videoId`, optional `commentId`, `nextPageToken`)
   - Returns top-level comments (or replies when `commentId` is passed). Keep
     `videoId` and `commentId` as strings.
5. `hasdata_tiktok_profile_getTikTokProfile` (`handle`)
   - Fetches one public creator profile (followers, likes, videos, bio, bioLink).
   - **Check `profile` key** before reading fields in case the handle does not exist.
6. `hasdata_tiktok_posts_getTikTokPosts` (`handle`, optional `nextPageToken`)
   - Fetches ~30 most recent videos for an account. Note `hashtags` and `mentions`
     may be absent on posts without them.

## Credit Budget Discipline

Every successful tool call costs **10 HasData credits** (free tier = 1,000
credits/month = 100 calls). Follow these rules unless the user asks for a deeper
crawl:

- **Default budget per niche run**: **4 to 5 tool calls (40–50 credits)**.
- **Never paginate blindly** — one page (~30 videos) is usually enough to spot
  outliers.
- **Never spend a transcript call blindly** — check whether a video carries a
  non-empty `subtitles` array in the Discover/Posts response before calling
  `hasdata_tiktok_transcript_getTikTokTranscript`.
- **Skip redundant profile calls** — Discover and User Search results already
  include author follower counts.

## Step-by-Step Research Procedure

### Step 1: Discover What Is Ranking (1–2 Calls)
- Call `hasdata_tiktok_discover_getTikTokDiscover` with the user's niche or seed
  keyword (pass `country` only if it is one of the 26 supported codes: `US`,
  `CA`, `MX`, `BR`, `AR`, `CO`, `CL`, `GB`, `DE`, `FR`, `IT`, `ES`, `NL`, `PL`,
  `SE`, `IE`, `TR`, `JP`, `KR`, `ID`, `SG`, `TH`, `VN`, `PH`, `AU`, `IL`;
  otherwise omit `country`).
- If the Discover response has no `videos` array (no Discover page for that
  keyword), call `hasdata_tiktok_search_getTikTokSearch` with `type: "video"`.
- From the returned videos, score and rank the top **5–8 breakout videos** using:
  - **Breakout Ratio**: `plays / max(author.followers, 1)` (videos outperforming
    the creator's follower count signal strong topic/algorithm pull, not just
    creator fame).
  - **Save & Share Rate**: `(collects + shares) / max(plays, 1)` (signals high
    value and viral distribution).
  - **Recency & Duration**: note sweet-spot video length in seconds.

### Step 2: Pull Winning Transcripts & Hooks (2–3 Calls)
- Pick the **top 2–3 breakout videos** that have captions (`subtitles` present,
  or highest engagement if from search).
- Call `hasdata_tiktok_transcript_getTikTokTranscript` for each (pass `videoId`
  as a string).
- Extract from each transcript:
  - **Opening Hook (0–3 seconds)**: exact opening phrasing and curiosity gap.
  - **Pacing & Structure**: how quickly they get to the point, pattern interrupts,
    and payoff timing.
  - **Spoken SEO Keywords**: exact phrases repeated aloud (TikTok indexes spoken
    audio/captions for search ranking).

### Step 3: Mine Audience Questions from Comments (Optional, 1 Call)
- On the #1 highest-comment breakout video, call
  `hasdata_tiktok_comments_getTikTokComments` (`videoId` as string).
- Extract top viewer questions, confusion points, objections, and requested
  follow-ups — these are ready-made viral follow-up topics.

### Step 4: Synthesize Viral Strategy & Save Deliverable
Save the complete report to `research/tiktok/<niche-slug>-<YYYY-MM-DD>.md` in the
workspace root (`c:\research_automation\research\tiktok\`) using this structure:

1. **Research Snapshot** — niche, country, date, credits used, and sweet-spot
   video duration.
2. **Top Breakout Videos** — table with Creator (`@handle`), Plays, Likes,
   Shares, Saves/Collects, Duration, Breakout Ratio, URL, and Why It Worked.
3. **High-Ranking SEO Keywords, Hashtags & Categories** — grouped into:
   - Primary Search Keywords (use in spoken intro, on-screen title, and caption)
   - Long-Tail / Question Keywords (great for TikTok Search traffic)
   - Proven Hashtags (3–5 niche + broad tags actually used by top rankers)
   - TikTok Topic Categories (from Discover `categories`)
4. **Winning Hook Patterns & Audience Pain Points** — exact hook formulas seen
   in transcripts + top comment questions/objections.
5. **5 Viral Video Concepts** — for each concept provide:
   - Working Title & Angle
   - 0–3s Spoken Hook + On-Screen Text Hook
   - Format & Target Length (e.g., 35–45s talking head + screen demo)
   - Spoken SEO Keywords to include naturally
   - Caption + 4–5 Hashtags
6. **Ready-to-Film Script Outline (Top Pick)** — full beat-by-beat script for
   Concept #1 (or the user's chosen concept):
   - `0:00–0:03` Hook (Visual + Spoken + On-Screen Text)
   - `0:03–0:10` Problem / Stakes
   - `0:10–0:35` Core Value / Step-by-Step Payoff
   - `0:35–0:45` Twist / Proof + Loopable CTA (comment-driving prompt)

## Competitor Account Audit Variant

When the user gives a specific `@handle` instead of a niche:
1. Call `hasdata_tiktok_profile_getTikTokProfile` (1 call) and
   `hasdata_tiktok_posts_getTikTokPosts` (1 call).
2. Identify the creator's top 3 outlier videos (highest plays/saves vs their
   median) and bottom 3 underperformers.
3. Pull transcripts on the top 2 outliers (2 calls) to reverse-engineer their
   hook style, pacing, and repeatable content pillars.
4. Save the teardown to `research/creator-<handle>-<YYYY-MM-DD>.md`.
