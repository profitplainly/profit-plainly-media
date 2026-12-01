# Schedule log

| date | channel | slug | buffer post id |
|---|---|---|---|
| 2026-12-01 | instagram | w01-1-profit-vs-bank | 6b0e1f1e01e10610fb6b0a9d |
| 2026-12-02 | instagram | w01-2-tax-setaside | 6b0e1f3b0349b74ed56df418 |
| 2026-12-03 | instagram | w01-3-real-hourly | 6b0e1f3b5bfeac8b3a0d11f1 |
| 2026-12-04 | instagram | w01-4-pay-yourself-first | 6b0e1f3cec6227c37e1256de |

Notes (2026-11-30 setup):
- Week-1 posts w01-5, w01-6, w01-7 are already rendered in posts/2026-12-w1/ and NOT yet scheduled. The next batch run should schedule these first (Instagram Dec 5-7) before writing new content.
- Pinterest: board "Small Business Money Tips" was created but Buffer had not picked it up yet (get_channel boards = []). Each run: check boards; if present, schedule pins (one/day, 19:00) for any w01 post not yet pinned, oldest first, within the 10-post limit. If still empty, skip Pinterest and remind David to refresh the Pinterest connection in Buffer.
