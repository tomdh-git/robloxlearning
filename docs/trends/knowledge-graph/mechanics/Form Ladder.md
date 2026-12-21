---
type: mechanic
tags: [mechanic, evergreen]
first_seen: 2026-12-17
---
# Form Ladder

> **In one line:** A fixed list of bodies you grow through, each bigger with one new move, shown as the next picture and a bar.

## How it works
Ant Evolution: 18 stages from egg and larva to Solar Ant, each needing about twice the last ("Larva 135, Baby Ant 300, Worker 660 ...", TOLD) and each adding a move (Roll, Pounce, Leaf Shield, Charge, Jaw Snap, Sting). Bug Evolution used a branching **tree** with coins and level locks (TOLD); Fish Evolve offers a **pick of several** creatures at each level (SEEN).

## Why it works
Each step is a short, visible goal ([[Goal Gradient Effect]]), a new self ([[Transformation and Identity]]) and a slot filled ([[Completion and Collection Drive]]). Showing the next form's silhouette is [[Future-Self Framing]].

## How to build it in Roblox
- One module with the list: name, size, bar target, move, model id. The server swaps the character model on molt; keep the old one briefly as a shed shell.
- Top-centre bar with the next form's picture and "x / y". One button (or automatic) to molt.
- Use the Character Controller Library for movement per form; tune speed and jump per form with ability attributes.

## Tuning tips
- First three forms in under 90 s; then 2–4 minutes each; last forms 10+ minutes.
- A straight line is simpler than a tree. Choice can come from skins or a 2-way fork late, not from coins plus levels.

## Pitfalls
- Two currencies per step (level and coins) and a tree panel (Bug Evolution's mistake).
- Forms that only scale up the same model: each form needs a new silhouette.
- Too many forms: 18 forms means most look alike. 6–10 strong ones beat 30 weak ones.

## Seen in
[[Ant Evolution]], [[Bug Evolution]], [[Fish Evolve]], [[Spider Evolution]]

## Imagine further
- **Vehicles:** tricycle → bike → scooter → car → monster truck, each with a new move.
- **Food:** seed → sprout → flower → tree → walking tree.
- **Weather:** breeze → gust → storm → tornado → hurricane eating the map.
- **Robots:** a toaster that adds one part per form until it's a mech.
- **Sound:** a hum that grows into a choir, each form adding a voice.

## Related
[[Molt Reveal]] · [[Size Gating]] · [[Rebirth and Prestige]] · [[Area Gating]]
