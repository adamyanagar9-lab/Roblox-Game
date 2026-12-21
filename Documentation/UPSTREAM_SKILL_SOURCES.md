# Upstream Roblox Skill Libraries

This kit is a curated integration, not a blind mirror. The local skills are original project-specific workflows informed by the topics and organization of the upstream libraries below. Read upstream material and retain its notices before copying any substantial text or files. Do not bulk-copy sources with unknown or mixed licenses.

| Source | Coverage | License/usage note | URL |
|---|---|---|---|
| justOzy/Roblox-Skills | 12 skills: Luau, architecture, RPG, data stores, economy, remotes, security, GUI, animation, performance, monetization | Repository compilation layer is MIT; its own notice says skill contents retain upstream licenses. Use the router and attribution file to identify per-skill terms before vendoring. | https://github.com/justOzy/Roblox-Skills |
| TabooHarmony/roblox-brain | 29 skills across core, gameplay, design, tools | MIT repository license. Curated topic reference; preserve MIT notice if files are copied later. | https://github.com/TabooHarmony/roblox-brain |
| flatbedj/roblox-skills | 19 Luau/Roblox skills including Studio MCP, Open Cloud, networking, UI, performance | License file was not found at repository root during this audit. Reference only until license is verified. | https://github.com/flatbedj/roblox-skills |
| luumenlabs/luau-skills | Luau core/types/performance, Roblox APIs, networking, data, cloud | Repository advertises MIT. Preserve notice if files are copied later. | https://github.com/luumenlabs/luau-skills |
| brockmartin/roblox-game-skill | Full lifecycle Roblox game development, MCP Studio workflow and references | Verify current license and per-file notices before copying. Reference only for now. | https://github.com/brockmartin/roblox-game-skill |
| MintCodes/roblox-dev-skills | 34 skills, handbook, project templates, resource links | License was not established in this audit. Reference only until verified. | https://github.com/MintCodes/roblox-dev-skills |
| juanc07/roblox-game-development-skill | Safe feature development, mobile-first UI, persistence, security, QA | Verify current license before copying. Its workflow principles are reflected in our original QA and engineering skills. | https://github.com/juanc07/roblox-game-development-skill |

## Coverage merged into this kit
Luau syntax/types; Roblox APIs and architecture; server/client networking; persistence; security; UI/HUD; animation; NPCs; physics; terrain/building; Studio MCP; Open Cloud; economy; quest/progression design; monetization; performance; mobile-first design; testing; debugging; release workflow; asset pipeline; and game marketing/art direction.

## Update procedure
When new skill repositories are found: inspect root license, skill-level licenses, maintenance/activity, compatibility with Codex Agent Skills, and overlap. Add the source here first. Import only compatible material with notices preserved; otherwise write an original skill and link to the upstream reference.
