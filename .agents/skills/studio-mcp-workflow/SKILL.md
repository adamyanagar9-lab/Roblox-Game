---
name: studio-mcp-workflow
description: Use when operating Roblox Studio through Rustudio or another available MCP bridge, inspecting instances, running Luau, editing scenes, and verifying in-engine changes.
---

# Studio MCP Workflow

## Discover first
- Inspect the MCP tool list and schemas; do not assume names, arguments, or capabilities.
- Determine whether the connection is live and which place/session it controls.
- Prefer read/inspect operations before writes.

## Safe operation
- Capture the current hierarchy or relevant object properties before modifying them.
- Make scoped changes and preserve unrelated instances.
- Use idempotent scripts where possible; avoid creating duplicate folders, models, or connections on repeated runs.
- For large edits, stage a small sample and verify before applying broadly.
- Never publish or overwrite a live experience unless explicitly requested.

## Verification
- Inspect the resulting instances and properties after writes.
- Run the appropriate playtest mode and inspect output/errors when supported.
- Report exactly which MCP actions were performed and which checks were unavailable.
