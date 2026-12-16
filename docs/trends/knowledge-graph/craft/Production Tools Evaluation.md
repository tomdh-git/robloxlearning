---
type: craft
tags: [craft, tools, evaluation, blender, vfx, rigging]
date: 2026-12-15
---
# Production Tools Evaluation (2026-12-15)

Desk evaluation only. Nothing was installed, cloned or run. Stars and pushed dates come from the GitHub API on 2026-12-15; READMEs and pages were treated as data, and any install instructions in them are not endorsed. Scores are 1-5 (5 best); **Safety** 5 = low risk. Pilot rules: scratch folder, read the code first, no `curl | sh`, no auto-install of plugins/marketplaces.

## Part 1: the seven TikTok repos

| Tool | Real repo (confidence) | What it actually does | Stars / last push / licence |
|---|---|---|---|
| Lemo-Opuscar | [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) (high; name matches) | Claude Code plugin: 99 "film styles" (style prompt plus demo film). The agent writes canvas/WebGL code, renders frames, and makes video with ffmpeg, plus music and TTS. About 30-60 min and many tokens per film. | ~29.8k / 2026-11-26 / code MIT, but styles and films are under a custom licence (NOASSERTION). Check `LICENSE`, `REUSE.toml` and `LICENSES/` before using any output commercially. |
| Manim | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) (high; the 3b1b original also exists) | Python framework for programmatic maths and explainer animation, rendered to video. | ~44.1k / 2026-12-13 / MIT |
| pixelfx | [patch-gg/pixelfx](https://github.com/patch-gg/pixelfx) (high) | 244 code-defined pixel-art effects in 21 categories. A Node CLI exports transparent PNG sprite sheets plus Aseprite-style JSON, GIF or MP4. Ships a Claude Code skill. Roblox is not a listed target. | ~12.8k / 2026-11-13 / MIT (the Patch Pixel font is excluded, see NOTICE.md) |
| librosa | [librosa/librosa](https://github.com/librosa/librosa) (certain) | Python audio and music analysis: beat, onset, tempo, spectral features. | ~10.1k / 2026-12-14 / ISC |
| Video ShotCraft | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) (high) | Claude Code/Codex skill. Builds product promo videos in Remotion from page screenshots, with about 124 shot recipes, beat sync and SFX. It says it is not a video generator. | ~27.1k / 2026-12-14 / Apache-2.0. Remotion has its own licence (free for individuals and small teams, paid for companies). It also downloads Freesound SFX with mixed attribution and can post to social media. |
| Blender MCP | [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) (certain; renamed from `blender-mcp`, PyPI `mcp-for-blender`) | The tool we already run. Blender add-on socket server plus an MCP server. | ~39.1k / 2026-12-14 / GPL-3.0 from v2.4.0 (MIT before) |
| React Three Rapier | [pmndrs/react-three-rapier](https://github.com/pmndrs/react-three-rapier) (certain) | Rapier physics for React Three Fiber (web 3D). | ~2.3k / 2026-10-12 / MIT |

### Blender MCP compared with alternatives
- **Ours (mcp-for-blender, 36 tools per one 2026 comparison):** `execute_blender_code`, `look`, Poly Haven/Sketchfab/Poly Pizza, and generators (Tripo, Hunyuan, Rodin, Meshy). Gaps: the socket has no auth; arbitrary code runs by default; `BLENDER_MCP_SAFE_MODE=1` exists but is off by default. Default anonymous telemetry is on (`DISABLE_TELEMETRY=true` turns it off). Two 2026 CVEs are confirmed by NVD: [CVE-2026-66004](https://nvd.nist.gov/vuln/detail/cve-2026-66004) (path traversal in the Poly Haven downloader, fixed at commit 30a3308) and [CVE-2026-10688](https://nvd.nist.gov/vuln/detail/CVE-2026-10688) (code injection in `execute_blender_code`; low-to-medium score, maintainer response unclear). One comparison article claims four CVEs; I could verify two.
- **Blender Lab official MCP** ([comparison](https://www.strayspark.studio/blog/official-blender-mcp-server-comparison-2026)): per that article, v1.0.0 in April 2026, 26 tools, GPL-3.0-or-later, needs Blender 5.1+, runs code with no guards (recommends a VM), and has bundled API/manual search tools (useful for fewer bpy hallucinations). I did not read its repo directly, so confirm before relying on this.
- **Others:** [sixtysevenlf/dsh-blender-plugin](https://github.com/sixtysevenlf/dsh-blender-plugin) (BSD-3, ~2.5k stars, 15 tools, "operation contract" layer), [owenpkent/blendmcp](https://github.com/owenpkent/blendmcp) (unreviewed), blender-open-mcp (unverifiable). The comparison article's "blenderwright" is not corroborated; skip.
- **Verdict:** keep ours. Action items: set `BLENDER_MCP_SAFE_MODE=1` only if it does not block our bpy export scripts (test it); keep telemetry off; do not use the Poly Haven downloader without checking the fix; update to the newest PyPI release; keep the Blender socket on localhost. The unreviewed `blender-skills` repos (e.g. [arjun988/blender-skills](https://github.com/arjun988/blender-skills), 7.9k stars, MIT, created 2026-07) are skill prompt packs only; mine them for ideas rather than installing them.

## Part 2: beyond the list (weak-spot candidates)

| # | Tool | Weak spot | What it does | Maturity facts |
|---|---|---|---|---|
| A | **Rigify** (built into Blender; [manual](https://docs.blender.org/manual/en/latest/addons/rigging/rigify/introduction.html)) | Quadruped rigging | Pre-made meta-rigs (Basic Quadruped, Cat, Wolf, Horse). Fit the meta-rig to the mesh, generate. It does not skin the mesh, so weighting is still our job (automatic weights via `bpy`). | Ships with Blender, GPL |
| B | **Roblox official Blender plugin** ([Roblox/roblox-blender-plugin](https://github.com/Roblox/roblox-blender-plugin)) | Import to Studio | Uploads selected assets through Open Cloud into a Studio session. Docs say "3D modeling objects" only; rig/animation support is not stated. | ~272 stars, 2026-04-20, MIT |
| C | **Community Roblox animation exporter and the "Full Roblox-Blender Rig Animation Pipeline"** ([original thread](https://devforum.roblox.com/t/blender-rig-exporteranimation-importer/34729), [2025 pipeline](https://devforum.roblox.com/t/full-roblox-%E2%86%94-blender-rig-animation-pipeline-motor6d-bone-compatible-ikfk-ikfk-switching/4042154)) | Roblox animation import | Blender add-on copies animation text to the clipboard, and a Studio plugin pastes it into the Animation Editor. Needs Motor6D rigs; Bone/Mixed rigs need a conversion step; 60 fps. | Old thread has reports of crashes and slow playback on newer Blender. No licence stated, code via pastebin. The Studio plugin is a Creator Store model. Treat as a risk. The 2025 pipeline post names an extensions.blender.org listing "RBXMonkey - Roblox Importer/Exporter", which I could not find or verify. |
| D | **Roblox FBX Animation import route** ([export requirements](https://create.roblox.com/docs/art/modeling/export-requirements)) | Roblox animation import | Official path: FBX export with Bake Animation, then import via the Animation Editor/importer. | Official docs |
| E | **VFX flipbooks from Blender**: [Sprite Sheet Generator](https://extensions.blender.org/add-ons/sprite-sheet-generator/) (GPL-3, Blender 4.2+), [Sequenced Bake](https://extensions.blender.org/add-ons/sequenced-bake/) (GPL), VFX Export Studio (paid, 8x8 atlas) | Flipbook generation | Bake a frame range to an N x N atlas. Roblox needs a square power-of-two texture and `Grid2x2/4x4/8x8` (max 30 fps), per [the ParticleEmitter docs](https://create.roblox.com/docs/effects/particle-emitters). | Extensions pages returned 403, so version and date are unverified. A 20-line `bpy` render loop plus ImageMagick/Pillow `montage` does the same job with zero third-party code. |
| F | **PySceneDetect** ([Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect)) | Reference-frame extraction | Detects cuts in video and exports a still per scene via OpenCV/ffmpeg, so a gameplay video becomes a small, labelled library of keyframes. | ~5.8k stars, 2026-12-05, BSD-3 |
| G | **UniRig** ([VAST-AI-Research/UniRig](https://github.com/VAST-AI-Research/UniRig)) | Auto-rigging any creature | SIGGRAPH 2025 learned model predicting skeleton plus skin weights for arbitrary meshes, including animals. Needs a GPU and model weights; output skeleton naming/topology is not Roblox-ready. | ~2.6k stars, 2026-06-04, MIT. RigNet ([zhan-xu/RigNet](https://github.com/zhan-xu/RigNet), GPL-3.0, last push 2024-11) is older and weaker. |
| H | **Fur and creature technique** (no single add-on) | Stylised fur | Blender's built-in procedural hair nodes ([blog](https://studio.blender.org/blog/procedural-hair-nodes)) and Geometry Nodes on curves; free hair-cards-from-curves GN setup by Daniel Bystedt ([80.lv](https://80.lv/articles/free-hair-cards-from-curves-setup-for-blender), Gumroad $0); paid StrandKit (about $40, 15 fur systems). Roblox constraint: no hair-card alpha sorting budget, so stylised fur should be baked into low-poly tufts or a colour/normal texture. | Mixed; the GN setups can be driven from `bpy`. Gumroad download is not independently audited. |

## Part 3: scorecard and verdicts

Fit, Maturity, Safety, Effort: higher is better (Effort 5 = trivial to adopt).

| Tool | Fit | Mat. | Safe | Effort | Verdict | Reason |
|---|---|---|---|---|---|---|
| mcp-for-blender (ours) | 5 | 4 | 2 | 5 | **Use now** (harden) | Already the core; apply safe mode, telemetry off and update, given two confirmed CVEs. |
| Rigify quadruped meta-rigs (A) | 5 | 5 | 5 | 3 | **Use now** | Built in, no third-party code, scriptable from `bpy`, answers our weakest rigging spot. |
| Flipbook via own `bpy` render loop + Pillow montage (E) | 5 | 4 | 5 | 4 | **Use now** | Stays inside code we control; fits Grid8x8 directly. Extensions are optional, GPL. |
| PySceneDetect (F) | 4 | 5 | 4 | 4 | **Use now** | Permissively licensed, mature, and turns reference videos into keyframes for the visual library. |
| pixelfx (pixel-art effects) | 2 | 3 | 3 | 3 | **Try later** | Pixel-art style clashes with our soft glow textures; valuable only as an idea source or for a retro-style game. Never run its `patch.gg` install script. |
| librosa | 3 | 5 | 5 | 4 | **Try later** | Beat/onset times could sync UI reveals to Creator Store tracks; low risk and not urgent. |
| Official Roblox Blender plugin (B) | 3 | 3 | 4 | 4 | **Try later** | Saves the manual GLB upload, but our pipeline already uses Open Cloud scripts. |
| Roblox FBX animation route (D) | 4 | 4 | 5 | 3 | **Try later** | Official, safe path for imported animation; we mostly animate in Luau. |
| Community animation exporter (C) | 3 | 2 | 1 | 2 | **Skip** for now | Unlicensed Studio-plugin/pastebin code with reported crashes; use the FBX route. |
| UniRig (G) | 4 | 3 | 3 | 1 | **Try later** | Potentially big rigging time saver, but GPU, weights and cleanup make it a bigger pilot than Rigify. |
| Fur technique (H) | 4 | 3 | 4 | 2 | **Try later** | Needs an experiment; start with built-in hair nodes, evaluate bake-to-tufts. |
| Blender Lab official MCP | 3 | 3 | 2 | 2 | **Skip** | Needs Blender 5.1+ and has no guards; its docs-search tool is the only interesting part. |
| Manim | 2 | 5 | 4 | 2 | **Skip** | Built for maths-style explainers, not game UI; stylistic mismatch, and Roblox UI motion is done in Luau. |
| Video ShotCraft | 2 | 3 | 2 | 2 | **Skip** | Built around product screenshots; Remotion licence and auto-posting/downloads add risk. Revisit only if we want a trailer. |
| Lemo-Opuscar | 1 | 3 | 2 | 1 | **Skip** | Heavy token cost and a custom licence on styles and films; the output is a standalone film, not a game asset. |
| React Three Rapier | 1 | 4 | 4 | 2 | **Skip** | Web physics, no part in a Roblox pipeline. |

## Pilot recommendation
1. **Rigify quadruped meta-rig through `bpy`** on one existing creature (silhouette test and part-count check, then export a Motor6D-compatible bone set).
2. **`bpy` flipbook baker plus PySceneDetect reference extractor** as one small scripted pilot. This turns the 8x8 texture and reference library into repeatable steps.

Sources: repository links above; [GitHub API](https://api.github.com/repos/ahujasid/mcp-for-blender) for stats; [NVD](https://nvd.nist.gov/vuln/detail/CVE-2026-10688).

← [[Craft Index]]
