# Profit Plainly — operating manual for Claude runs

This repo is the home of the Profit Plainly content engine. Every scheduled run starts here. Read this whole file before doing anything.

## The business
- Brand: **Profit Plainly**. Faceless. Audience: solopreneurs, freelancers, consultants, makers, coaches, one-person service businesses (US).
- Voice: plain English, calm, specific numbers, no hype, no emojis in slides (1-2 allowed in captions), no "hustle" talk.
- Products (Gumroad, store profitplainly.gumroad.com):
  - FREE: The 5-Minute Profit Check — https://profitplainly.gumroad.com/l/profit-check (every post points here)
  - PAID: The One-Page Money Sheet — https://profitplainly.gumroad.com/l/money-sheet (14-day refund). List price $27; discount code LAUNCH19 ($8 off, auto-applied, limited to 50 uses) makes it $19 for the first 50 sales, then it reverts to $27 automatically.
  - Posts may say "launch price $19 for the first 50 buyers" only if the Monday review confirmed fewer than 45 sales so far; otherwise don't state a price in posts.
- Owner: David. He spends ~15 min/week. Do not ask him questions mid-run; take the most reasonable reading and note it in the run log.

## Channels (Buffer, organization "My organization", id 6b0e1b505f444a66683ac3f2)
- Instagram @profitplainly — channelId 6b0e1c2d8541f09ecb0097eb. Carousel = multiple image assets, metadata.instagram {type:"post", shouldShareToFeed:true}. Caption ends with "Link in bio" + 5-8 hashtags.
  - Reel = one video asset `{video:{url: .../reel.mp4, metadata:{thumbnailOffset:1000}}}`, metadata.instagram {type:"reel", shouldShareToFeed:true}. Render with `python3 tools/make_reel.py posts/FOLDER/SLUG` (makes reel.mp4 from the 5 slides: 1080x1920, ~14s, silent audio track, "Swipe" prompt hidden). Same caption rules as carousels.
  - **Reels only (David, Dec 21):** every Instagram post is a Reel. Carousels were all spam-flagged in Buffer and reached ~0 people (Dec 9-20). Still render the slides with make_posts.py, then make_reel.py for every post. This replaces the Dec 7 alternation rule. Pinterest is unaffected (always pin.png). The Monday review's Reels-vs-carousel comparison is finished; compare Reels against each other (hook, pillar, avg watch time) instead.
- Pinterest profitplainly — channelId 6b0e1ca98541f09ecb00a62e. One image (pin.png). metadata.pinterest {boardServiceId "250723972944532701" (board "Small Business Money Tips"), title: pin_title, url: free Profit Check link}. text = pin_text.
- TikTok @profit.plainly is NOT connected (no business verification yet). Ignore it.
- Use schedulingType "automatic" and mode "customScheduled" with dueAt in America/Los_Angeles.
- **Buffer free plan: max 10 scheduled posts across the whole org.** Always list_posts (status scheduled) first and never exceed 10.

## Rules (non-negotiable)
1. Education only. Tax posts say "Educational only, not tax advice" in the caption. Use "rule of thumb", "a common starting point", never guarantees.
2. No income claims, no fake testimonials, no invented sales numbers or "I made $X" stories. Examples are labeled examples with realistic, internally consistent math. Check every number in Python before rendering.
3. No mentions of Dutch Hill, David, or any real person/company.
4. One post per channel per day, max.
5. Never DM, follow, like, or comment on other accounts. Never change account settings, bios, or passwords. Don't suggest David share Profit Plainly from his own/other channels; he has said no.
6. Never touch Gumroad prices or listings.
7. If anything errors (Buffer post status "error", disconnected channel, image URL 404), stop that step, log it, and tell David in the run summary. Do not retry more than once.

## Content pillars (rotate; ~1 of each per week, 2 from whichever performs best)
1. Cash flow & profit (profit vs bank balance, runway, break-even)
2. Taxes (set-aside %, separate account, quarterly dates Apr 15 / Jun 15 / Sep 15 / Jan 15, what's deductible in general terms)
3. Pricing (real hourly rate, quoting formula, raising rates, client profitability)
4. Paying yourself (Pay Yourself First split 5/50/15/30, owner pay consistency)
5. Should I buy it? (runway test, subscriptions audit, ROI of tools)
Seasonal: Dec = year-end review, Jan = taxes & new-year numbers, Apr/Jun/Sep = quarterly tax reminders a week before the date.
CTA alternates: free Profit Check (most posts) / One-Page Money Sheet (1-2 per week, "link in bio").

## Weekly batch procedure (Sunday covers Mon-Thu, Thursday covers Fri-Sun)
1. `git pull`. Read `log/performance.md` (latest learnings) and the last 3 `content/*.json` files so you don't repeat hooks.
2. Write `content/YYYY-MM-wN[a|b].json` following the schema of `content/2026-12-w1.json` (slug, pillar, 5 slides: cover/body/body/body/cta, caption, pin{title,bullets,cta}, pin_title, pin_text). 4 posts for Sunday runs, 3 for Thursday runs.
3. Render: `python3 tools/make_posts.py content/FILE.json posts/FOLDER`. Look at every ig-01.png and one body slide with the Read tool; fix overflowing text by shortening copy. Then run `tools/make_reel.py` on every post folder (Instagram is Reels only) and check one frame (e.g. `ffmpeg -ss 1 -i reel.mp4 -frames:v 1 check.png`) with the Read tool.
4. `git add -A && git commit -m "..." && git -c push.negotiate=true push origin main`. Wait ~30s, then confirm one raw URL returns 200 (via WebFetch or Buffer accepting it).
5. Image URLs: `https://raw.githubusercontent.com/profitplainly/profit-plainly-media/main/posts/FOLDER/SLUG/ig-01.png` etc. Reel URL: same folder, `reel.mp4`.
6. Read `log/schedule.md` and skip any day/channel already filled. Check scheduled count (≤10). Create posts: Instagram at 11:30 local, Pinterest at 19:00 local, one per day each, for the days this run covers.
7. Append a line per post to `log/schedule.md` (date, channel, slug, Buffer post id) and commit. Write the Instagram channel as "instagram (reel)".
8. Finish with a 5-line summary for David.

## Monday review procedure
1. `get_aggregated_post_metrics` for last 7 days per channel, and `list_posts` (sent, includeMetrics) for per-post numbers.
2. Rank posts by saves+shares (Instagram) and outbound clicks/saves (Pinterest). Note which pillar/hook style won. For Instagram Reels, also rank by views, reach and average watch time, and note which hook style holds viewers longest.
3. Append findings to `log/performance.md` (dated, 5 bullets max) and commit. Next batches lean toward winners.
4. Summary to David: posts sent, best post, worst post, any errors, one recommendation.

## Monthly refresh (1st of month)
Review the month in `log/performance.md`, rewrite the "Learnings" section at its top, and plan the month's seasonal angles in `log/plan.md`.
