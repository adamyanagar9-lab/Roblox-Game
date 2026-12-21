# Agent Instructions — Medieval World

## Mission
Build and maintain a polished, bright-medieval-fantasy Roblox open-world RPG. The game should feel cohesive, explorable, readable on mobile, and reliable in multiplayer.

## Mandatory workflow
1. Inspect the existing game repository, relevant files, current Studio hierarchy, and available MCP tools before editing.
2. Load only the skill(s) relevant to the task from `.agents/skills/`.
3. Search `Assets/ASSET_CATALOG.md` and the local asset library before making a new mesh or requesting one.
4. Write a short plan with files/systems affected, risks, and verification steps.
5. Make the smallest coherent change. Preserve existing working systems and data schemas.
6. Run static checks and actual Studio playtests when the tools are available. Clearly distinguish tested, statically reviewed, and unverified work.
7. Update docs, asset manifests, and attribution when adding systems or third-party assets.
8. For any environment/world-building task, load `.agents/skills/world-placement/SKILL.md` and follow its planning, placement-manifest, and verification gates before bulk placement.

## Roblox engineering rules
- Use Luau with `--!strict` where practical and meaningful types for public module interfaces.
- Keep authoritative gameplay state on the server: inventory, currency, rewards, combat outcomes, progression, and persistence.
- Validate every client-to-server request. Apply rate limits and bounds checks to remotes.
- Never trust client-provided prices, damage, ownership, rewards, or progression.
- Use a single clear owner for each piece of state; avoid duplicated sources of truth.
- Handle player leaving, respawning, reconnecting, retries, and shutdown paths.
- Prefer modular, testable services and explicit dependencies over giant scripts.
- Never invent Roblox APIs or MCP tool capabilities. Check current API docs or inspect available tools.

## World and asset rules
- Prefer reusable modular kits over one-off scenery.
- Keep collision geometry simpler than visual geometry when appropriate.
- Use shared material/texture atlases where practical; avoid needless unique materials.
- Use terrain and water systems for broad natural features when they look better and perform better than thousands of tiny parts.
- Keep imported meshes within Roblox limits and test scale, pivots, collision, texture paths, and mobile rendering.
- Do not generate a new asset when a suitable licensed catalog asset already exists.
- Record creator, source URL, license, pack/version, import date, and any modifications in `Assets/ASSET_MANIFEST.csv`.

## Visual quality gate
Before accepting a scene, check silhouette, scale, palette, lighting, composition, material consistency, clutter, navigation readability, and mobile legibility against `Documentation/ART_DIRECTION.md`.

## Safety and integrity
- Never commit API keys, tokens, cookies, private credentials, or personal data.
- Never claim a test passed unless it was run and its result observed.
- Do not delete or mass-rewrite project content without a scoped plan and approval.
- Respect upstream licenses; do not copy skill text or assets from sources whose license is unknown or incompatible.

## Completion report
Every task report must include: summary, files changed, systems affected, tests actually run, test results, known limitations, and next step.
