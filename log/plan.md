# Content plan

## January 2027
_Written 2027-01-01 (monthly refresh). December: 61 posts, 0 saves/shares/follows, Instagram reach falling to ~1 per Reel in the last week (see Learnings in performance.md). January has two jobs: ride the tax/new-year season, and find a Reel format that people watch past 2 seconds._

### Seasonal theme: taxes + new-year numbers
1. **Jan 15 Q4 estimated tax (Fri Jan 15, 2027):** main reminder Fri Jan 8 (a week before, per CLAUDE.md), short "tomorrow" nudge Thu Jan 14. Don't repeat the w04-6 sizing math; use a new example. Educational only, not tax advice.
2. **1099s for contractors paid in 2026:** the usual Jan 31 date falls on a Sunday, so it moves to Mon Feb 1, 2027. The reporting threshold changed for 2026 payments; look it up on irs.gov before writing, and if unsure leave the dollar threshold out. Post the week of Jan 18.
3. **Tax folder / records for filing season:** what to gather once 1099s and bank statements arrive (late January). General terms only.
4. **New-year numbers:** first money date of 2027 (Mon Jan 4), January cash gap from slow December invoicing, owner pay set from a 3-month average.
5. **Raise rates for new clients in January:** the 2026 raise-rates posts went out in December; January is about the math of a raise, not the email.

### Pillar lean
Taxes and cash flow get 2 slots a week (December winners + the season). Pricing, paying yourself and should-I-buy-it get 1 each, rotating, so ~7 per week. Money Sheet CTA 1-2 per week; Profit Check on the rest. No price in posts until David confirms sales are under 45.

### Week-by-week (Reels on IG 11:30 PT, pins 19:00 PT)
| week | dates | batch file(s) | lean | notes |
|---|---|---|---|---|
| w1 | Mon Jan 4 - Sun Jan 10 | 2027-01-w1a (Jan 4-7), 2027-01-w1b (Jan 8-10) | Cash flow + taxes | Jan 4 money date. Jan 8 Jan 15 reminder. Start Reel test (a): attach Instagram audio. |
| w2 | Jan 11-17 | 2027-01-w2a / w2b | Taxes + cash flow | Jan 14 nudge. Keep audio if Jan 11 review shows any lift; else test (b) frame-1 big number only. |
| w3 | Jan 18-24 | 2027-01-w3a / w3b | Taxes (1099s, records) + pricing | 1099 post; raise math. |
| w4 | Jan 25-31 | 2027-01-w4a / w4b | Cash flow + paying yourself | End-of-January review; first-month check of 2027 numbers. |
(Jan 1-3 are already covered by 2026-12-w5b.)

### Reel format tests (one change at a time, judge at each Monday review)
- (a) Instagram audio: pick a calm, instrumental track via Buffer `search_instagram_audio` and pass it as `metadata.instagram.audio`. Log which track in schedule.md.
- (b) Frame 1 = the single key number in large type (e.g. "$7,200"), title underneath. Both December winners had a concrete number or promise up front.
- (c) Shorter Reel (~7s) only if make_reel.py gets a duration option; otherwise skip.
Success bar for January: any Reel above 3s avg watch, or the first save/share/follow.

### Fresh hook ideas (none used in December)
Math checked in Python on 2027-01-01. Re-check in the batch before rendering.
1. "Jan 15 is a Friday. Is your Q4 payment ready?" (taxes; new example, not w04-6's $18,000)
2. "Paid a contractor in 2026? Feb 1 is the 1099 date this year." (taxes; Jan 31 is a Sunday. Check the threshold first)
3. "Your December invoices are January's cash." (cash flow; invoice sent Dec 20 on net-30 arrives ~Jan 19)
4. "3 slow weeks x $1,500 = a $4,500 gap." (cash flow; plan the January dip)
5. "A 10% raise on $6,000 a month is $7,200 a year." (pricing; 6,000 x 0.10 x 12 = 7,200)
6. "Raise 10%, lose 1 client in 10: revenue -1%, hours -10%." (pricing; 1.1 x 0.9 = 0.99)
7. "Your oldest client may pay 25% less than your newest." (pricing; $60 vs $80 an hour, 60/80 = 0.75)
8. "Set owner pay from your slowest 3 months, not your best." (paying yourself)
9. "Same pay day every month. Even in January." (paying yourself; consistency, e.g. the 1st and the 15th)
10. "$2,400 in, $600 to taxes. Before lunch." (taxes; 25% same-day habit, common starting point)
11. "A $600 tool that saves 4 hours a month pays back in under 2 months." (should I buy it; 4 x $80 = $320/mo, 600/320 = 1.9 months)
12. "$7,500 in. $2,100 costs. $4,000 you. $1,400 profit." (cash flow; profit after owner pay, 7,500 - 2,100 - 4,000 = 1,400)
13. "Break-even: $1,800 / 0.90 = $2,000 a month." (cash flow; fixed costs / (1 - variable cost %), 10% variable)
14. "The first money date of 2027 is Monday." (cash flow; Jan 4, reuse the winning w03-2 structure with new numbers)
15. "3 things to track from Jan 1: miles, software, home office." (taxes; general deductible categories, educational only)
16. "What to gather before you file: a 6-item tax folder for January." (taxes; Pinterest checklist, don't repeat w03-4 wording)

### Pinterest notes
- Keep "how to calculate" / checklist titles with the number in the title. Hooks 4, 5, 11, 13 and 16 make natural pins.
- Pins keep going to the free Profit Check.

### Open decisions for David (not actioned)
- **Sales count / price line:** confirm the Money Sheet sales count (last confirmed 0 on Dec 7) so posts can use "launch price $19 for the first 50 buyers" again.
- **Reach:** if audio and frame-1 tests don't move watch time by the Feb 1 refresh, the static-slide Reel format itself needs rethinking (e.g. a different video style). That is a bigger change to the engine and needs his call.
- **TikTok:** still needs business verification on @profit.plainly before Buffer can connect it. Static-slide video may do better there than on Instagram.
- **Buffer upgrade:** the free 10-post cap works for the current rhythm, but Insights only go back 31 days, so month-over-month comparisons rely on the weekly notes.
- **ManyChat:** comment-to-DM delivery of the Profit Check conflicts with CLAUDE.md rule 5 (no DMs). Needs his explicit OK and a rule change. Low priority while posts get 0 comments.

## December 2026
_Written 2026-12-01 (monthly refresh). No performance data yet, so pillars stay evenly rotated until the Dec 7 and Dec 14 reviews pick a winner. From Dec 14, add a second post from the winning pillar each week._

### Seasonal theme: year-end review + set up 2027
December is when solopreneurs look back at the year and plan January. Angles:
1. **Year-end money review:** a 5-number review of 2026 (revenue, profit, owner pay, real hourly rate, tax set aside vs owed).
2. **"Don't buy it just for the write-off":** December pressure to buy gear before Dec 31. A deduction lowers taxable profit; it does not make the purchase free. Pair with the runway test. Educational only, not tax advice.
3. **Raise rates for January:** December is the natural time to send rate-increase notices (30 days' notice, effective Jan 1 or on new projects).
4. **Holiday slow season cash flow:** many service businesses get fewer December invoices and slower payments. Plan the January gap now.
5. **Jan 15 Q4 estimated tax:** lead-in in the last week of December. The main reminder goes out ~Jan 8 (January plan).
6. **Subscriptions audit before annual renewals:** many tools renew Jan 1.

### Week-by-week (one post per channel per day)
| week | dates | lean | notes |
|---|---|---|---|
| w1 (rest) | Dec 5–7 | already rendered | Schedule w01-5 can-i-afford-it, w01-6 price-a-job, w01-7 client-worth-it first (IG + pins). |
| w2 | Dec 7–13 | Year-end review + Cash flow | Open with the 5-number year-end review. 1 Money Sheet CTA. |
| w3 | Dec 14–20 | Should I buy it + Pricing | Write-off myth; raise-rates-for-January post. Lean toward the Dec 7/14 review winner. |
| w4 | Dec 21–27 | Paying yourself + light holiday | Keep posting (Dec 24–25 are fine to schedule; keep copy short and calm). Set your 2027 owner pay. |
| w5 | Dec 28–Jan 3 | Taxes + new-year numbers | "Jan 15 is coming" lead-in, 2027 tax set-aside account, first-week-of-January money routine. |

Pillar mix target for the month (~27 IG posts): cash flow 6, taxes 5, pricing 6, paying yourself 5, should I buy it 5. Shift by 2–3 toward the winner after Dec 14.
CTA: free Profit Check on most posts. Money Sheet 1–2 per week (the year-end review and 2027 owner pay posts fit it best). Price: 0 sales confirmed Dec 7, so Money Sheet CTAs may say "launch price $19 for the first 50 buyers" (re-check the count each Monday).

### Fresh hook ideas (not used in w1)
Check all example math in Python before rendering.
1. "Your 2026 in 5 numbers. Most people only know one." (year-end review, cash flow)
2. "A write-off doesn't make it free." (should I buy it; e.g. example: $1,000 purchase at 25% combined rate saves ~$250 in tax, still costs $750. Educational only)
3. "Raising your rates in January? Send the email in December." (pricing, with a 3-line email template)
4. "December is slow. January rent isn't." (cash flow, plan the holiday gap)
5. "What did you actually pay yourself this year?" (paying yourself, owner pay consistency)
6. "Cancel these before Jan 1 renewals hit." (subscriptions audit: list every tool, last used, keep/cut)
7. "$29/month is $348/year. Is it earning that?" (ROI of tools; 12 × 29 = 348 ✓)
8. "Your best client vs your busiest client. Not always the same." (client profitability, by revenue per hour)
9. "Open a second account before Jan 1." (taxes, separate tax account for 2027)
10. "The 15-minute money date: do it the first Monday of every month." (cash flow routine, new-year habit)
11. "Set your 2027 owner pay now, not when the money shows up." (paying yourself, fixed monthly amount from a 3-month average)
12. "One price increase, three ways: new clients, new projects, everyone." (pricing)
13. "Jan 15 is the last estimated-tax date for 2026 income." (taxes, last week of Dec; usual federal date, check with a tax pro)
14. "How many months could you go with zero invoices?" (runway, holiday-season framing)
15. "Your 2027 money calendar: 4 tax dates, 12 money dates, 1 rate review." (taxes / cash flow; Pinterest-friendly checklist)

### Pinterest notes
- Checklist and "how to calculate" formats suit Pinterest best. Hooks 1, 6, 10 and 15 make natural checklist pins.
- Pin titles should put the searchable phrase first ("Year end business checklist for freelancers…", "How much to save for self employment taxes…").

### Open decisions for David (not actioned)
- TikTok: needs business verification on @profit.plainly before Buffer can connect it.
- Buffer upgrade: the free 10-post cap means each batch must wait for earlier posts to send. A paid plan would allow a full week of scheduling.
- ManyChat (comment-to-DM delivery of the Profit Check): CLAUDE.md rule 5 forbids DMs, so this needs his explicit OK and a rule change.
- Sales count: the $19 launch-price line stays out of posts until a Monday review records sales below 45.
