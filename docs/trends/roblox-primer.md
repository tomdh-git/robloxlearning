---
title: Roblox Primer for Agents
type: evergreen
purpose: Everything an agent with zero Roblox knowledge needs before reading trend reports or designing a game
---

# Roblox Primer (evergreen)

Read this first if you know nothing about Roblox. It explains the platform's mechanics, audience and economics that shape *which games succeed*. It deliberately avoids naming this week's hits. Those live in the dated reports.

## 1. What Roblox is
- A platform where anyone builds **"experiences"** (games) in **Roblox Studio** using the **Luau** language (typed Lua). Players play them in one app across PC, mobile, console and VR.
- **Mobile is a huge share of players.** Assume touch controls, small screens and short attention. Design so a game works with one thumb.
- **The audience skews young** (kids and teens, plus a big adult segment). Readability, humour, bright visuals and *no-reading-required* onboarding matter more than on PC/Steam.
- Players arrive from **Charts, the Home "For You" feed, search, friends ("Join"), and ads/sponsorships**. The recommendation algorithm rewards **engagement and retention** (playtime, return rate, likes, spending), so the first session and the return rate decide visibility.

## 2. Key vocabulary
| Term | Meaning |
|---|---|
| **Experience / place** | A game (universe) made of one or more places (levels/servers). Each has a universe ID and place IDs. |
| **CCU / "playing"** | Concurrent users: players in the game right now. The main popularity number. |
| **Visits** | Total sessions ever. |
| **Like %** | Upvotes ÷ votes. Above 90% is excellent. Below 75% is a warning sign. |
| **Favorites** | Players who bookmarked the game. They get update notifications. |
| **Server / max players** | Each server instance holds N players (commonly 4–50). Short-session sims often use 5–8. |
| **Robux (R$)** | Premium currency bought with real money. Developers earn a share (via DevEx). |
| **Game pass** | A one-time purchase giving a permanent perk (×2 money, auto-sell, VIP). |
| **Developer product** | A repeatable purchase (boosts, currency, eggs, skips). |
| **Premium / Roblox Plus** | Paid subscription. Games can grant subscribers perks, and Roblox pays developers for subscriber engagement. |
| **Badges** | Achievements shown on a player's profile. |
| **Codes** | Text codes from descriptions or socials that grant rewards. Used to drive likes, follows and updates. |
| **Group** | Community or studio page. Games often reward joining. |
| **Rebirth / prestige** | Reset progress for a permanent multiplier. |
| **Obby** | Obstacle course. A classic Roblox genre. |
| **Tycoon / simulator / incremental** | Roblox genre labels for build-and-earn, click-collect-upgrade and numbers-go-up games. |
| **Brainrot / meme** | Absurd internet-meme characters and humour, popular with young audiences. |

## 3. How Roblox games make money
1. **Game passes** (permanent perks) and **developer products** (consumables). A *price ladder* from about 3 R$ to about 3,500 R$ is typical. → `knowledge-graph/monetization/`
2. **Premium/Plus payouts** for subscriber playtime.
3. **Avatar items / UGC** and occasionally **merch tie-ins** for huge games.
4. **Ads and sponsorships** (spending to acquire players).

Short-session games monetize mainly through **convenience** (remove a friction), **multipliers** (×2), **timed boosts**, **random items** (eggs/cases, with odds disclosure) and **skip-time** products.

## 4. Platform rules that shape design (always check current docs)
- **Paid random items must disclose odds**, and some regions restrict them (use `PolicyService`).
- **Rewards in exchange for likes/favorites** and similar engagement may be restricted, so check current policy before tying rewards to them. *Asking* for likes is common.
- **Data stores should key player data by UserId** (privacy and right-to-be-forgotten compliance).
- **Text players write must be filtered** (TextService) before others see it.
- **Copying another game's name, characters, art, music or levels** is IP infringement and gets reported. Formats and mechanics are fair game.
- **Maturity labels** gate content intensity (horror, violence).
- **Exploiters exist**: keep currency, inventories and purchases **server-authoritative**.

Before building, an agent should query the Roblox Studio MCP's `get_best_practices` and skills. Engine APIs change faster than training data.

## 5. What a typical short-session hit looks like (structural, not this week's names)
- **Title** = verb + object (+ twist): see [[Title Formulas]] in the knowledge graph.
- **Loop** = act → collect → sell → upgrade → unlock new area ([[Core Loop Collect Sell Upgrade]]).
- **First minute** = premise, guide path, reward within seconds, badge, visible next goal ([[First 60 Seconds]]).
- **Returns** = capped offline earnings, timers, unfinished % meters, new content every few days ([[Come-Back Without Dailies]]).
- **Built fast** (weeks) and **updated constantly** (every few days), riding a format while it's rising ([[Trend Lifecycle]]).
- **Server size** 5–8, co-op friendly.

## 6. How trends behave on Roblox
Formats spread through **cloning**: once one verb+object game breaks out, dozens of reskins appear within 1–3 weeks. Most fail. A few variants with a real twist succeed. A format's life from emergence to saturation is often **4–10 weeks**. Long-lived games (years) are live-service RPGs or social roleplay with continuous content. See [[Trend Lifecycle]] and [[Clones Lose Twists Win]].

## 7. Where to go next
- `knowledge-graph/00 Start Here.md`: map of all evergreen knowledge.
- `concept-playbook.md`: turn any theme into concrete game options.
- The newest `YYYY-MM-DD_*.md` report: what's hot right now.
