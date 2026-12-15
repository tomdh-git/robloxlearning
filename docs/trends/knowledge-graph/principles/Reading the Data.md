---
type: principle
tags: [principle, evergreen]
---
# Reading the Data

> **In one line:** How to judge a Roblox game's health from public numbers.

## The principle
- **CCU (current players)**: real-time popularity. Compare within the same day and time.
- **Like %**: quality signal. Above 90% is great, 80–90% fine, below 75% is a warning (often clones or pay-walls).
- **Visits ÷ age**: momentum. Huge visits in weeks = breakout.
- **Created / updated dates**: a created-date cluster = a trend wave. An update within 1–2 days = active team.
- **Max players**: 4–8 = co-op or social-small. 20+ = horror or party. 50 = journey or social.
- **Pass count and prices**: monetization depth ([[Price Ladder]]).
- **Charts**: *Up-and-Coming* = emerging formats. *Top Trending* = breakout. *Top Playing* = incumbents. *Top Earning* = live-service monetization. *Top Rated* = niche quality.
- **For-You feeds are personalised**: treat them as a sample of the long tail, not the market.

Tooling: `docs/trends/tools/fetch_games.py` pulls these fields from public Roblox APIs.

## Related
[[Trend Lifecycle]] · [[Price Ladder]]
