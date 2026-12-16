# Tool scouting queue

Repos and tools the user suggests. Each is evaluated **before** it enters the workflow. Third-party code is untrusted: read it before running it, install it into an isolated folder, never use `curl | sh`, and check the licence and recent activity.

Full write-up with links, stats and scores: `docs/trends/knowledge-graph/craft/Production Tools Evaluation.md` (2026-12-15).

## From the user's TikTok, "7 GitHub Repos That Make Claude INSANE" (2026-12-14)

| Repo (as shown) | Real repo | Verdict | Why |
|---|---|---|---|
| Lemo-Opuscar | [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) (~29.8k stars, custom licence on styles/films) | **Skip** | Makes standalone code-rendered films at heavy token cost; licence unclear for outputs; no game asset value. |
| Manim | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) (~44k, MIT) | **Skip** | Maths-explainer look; our UI motion is done in Luau. |
| pixelfx | [patch-gg/pixelfx](https://github.com/patch-gg/pixelfx) (~12.8k, MIT) | **Try later** | Pixel-art sprite sheets clash with our soft glow style; idea source only. Do not run its `patch.gg` install script. |
| librosa | [librosa/librosa](https://github.com/librosa/librosa) (~10.1k, ISC) | **Try later** | Beat/onset times to sync UI reveals to Creator Store music; safe, not urgent. |
| Video ShotCraft | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) (~27k, Apache-2.0; Remotion licence separate) | **Skip** | Built for product-screenshot promos; auto-downloads and social-posting features add risk. Revisit for trailers. |
| Blender MCP | [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) (~39k, GPL-3.0; renamed from blender-mcp) | **Use now (harden)** | Already our core tool. Two 2026 CVEs confirmed (CVE-2026-66004, CVE-2026-10688): update, keep telemetry off, bind to localhost, test `BLENDER_MCP_SAFE_MODE=1`. |
| React Three Rapier | [pmndrs/react-three-rapier](https://github.com/pmndrs/react-three-rapier) (~2.3k, MIT) | **Skip** | Web physics; no role in a Roblox pipeline. |

## Found beyond the list (2026-12-15)

| Tool | Verdict | Use for |
|---|---|---|
| Rigify quadruped meta-rigs (built into Blender) | **Use now** | Rigging creatures via `bpy`. |
| Own `bpy` flipbook render loop + Pillow montage (Grid8x8) | **Use now** | ParticleEmitter flipbooks. |
| [PySceneDetect](https://github.com/Breakthrough/PySceneDetect) (BSD-3) | **Use now** | Keyframes from gameplay videos for the reference library. |
| [UniRig](https://github.com/VAST-AI-Research/UniRig) (MIT) | Try later | Learned auto-rig; needs GPU and cleanup. |
| Roblox FBX animation route; [official Roblox Blender plugin](https://github.com/Roblox/roblox-blender-plugin) | Try later | Safe import paths. |
| Community Roblox animation exporter (DevForum) | Skip for now | Unlicensed, reported crashes. |
| Stylised fur via built-in hair nodes / GN hair cards | Try later | Needs an experiment. |
| Blender Lab official MCP | Skip | Blender 5.1+, no guards. |

**Process:**
1. Find each repo's real URL, stars, last commit, licence and what it does. (Done 2026-12-15 for the seven.)
2. Score its fit with the pipeline: modelling, VFX flipbooks, animation timing, UI motion, store art or trailers, reference capture. (Done.)
3. Pilot only the top 1–2, in a scratch folder: Rigify quadruped via `bpy`; then flipbook baker plus PySceneDetect.
4. Document the result in `docs/trends/knowledge-graph/craft/` with a "use it / skip it, and why".

**Also:** keep researching beyond this list, e.g. other Blender add-ons for stylised creatures, flipbook VFX generators and Roblox-specific tools. These seven are a starting point, not the boundary.
