---
name: world-builder
description: Use when planning or building kingdoms, settlements, roads, rivers, forests, terrain, landmarks, level flow, and explorable Roblox environments.
---

# World Builder

## Planning pass
- Start from the world map and player journey, not isolated decorative objects.
- Define each region's identity, landmarks, routes, sightlines, traversal barriers, resource areas, and safe/contested spaces.
- Establish a modular grid, scale reference, terrain elevation bands, and road widths before placing repeated structures.
- Reuse catalogued licensed assets before proposing custom meshes.

## Environment composition
- Build a strong primary landmark, secondary points of interest, and readable navigation cues.
- Use road hierarchy: main routes, settlement streets, paths, bridges, and foot trails.
- Rivers need coherent source-to-outlet flow, banks, crossings, and terrain integration; do not place disconnected water tiles without a layout plan.
- Forests need varied tree silhouettes, density gradients, clearings, undergrowth, and sightline control.
- Avoid random prop scatter. Group props into intentional clusters and preserve player traversal space.

## Roblox implementation
- Prefer Terrain for broad ground and water where suitable; use mesh kits for authored banks, bridges, waterfalls, and set pieces.
- Use streaming-aware region organization and avoid excessive individual Parts.
- Keep decorative collision simple and ensure roads/bridges have predictable collision.
- Validate spawn locations, route widths, camera clearance, and mobile navigation.

## Output
Provide a region plan, asset list with source/license, approximate layout, implementation steps, and a playtest checklist before large-scale construction.
