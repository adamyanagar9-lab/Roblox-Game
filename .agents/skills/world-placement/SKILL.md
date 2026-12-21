---
name: world-placement
description: Plan and compose coherent Roblox environments. Use whenever creating, expanding, decorating, or rearranging terrain, roads, rivers, settlements, kingdoms, landmarks, forests, or other world geometry.
---

# World Placement & Composition

## Mission
Act as a professional level designer and environment artist. Place assets because they serve a defined spatial, visual, or gameplay purpose. Never scatter assets randomly or treat the asset catalog as a list of objects to distribute indiscriminately.

## Non-negotiable workflow

### 1. Inspect before designing
- Inspect the existing Roblox place, Workspace hierarchy, terrain, map boundaries, coordinate scale, spawn locations, existing roads/water, and available Studio/MCP capabilities.
- Read the project's map references, design notes, screenshots, and world map if supplied.
- Preserve established geography and existing authored work. Do not invent or relocate kingdoms, rivers, roads, or landmarks when the map reference already defines them.
- If essential map information is missing, identify the uncertainty and ask for the map/reference or clearly mark a provisional proposal. Do not silently pretend an invented layout is canonical.

### 2. Plan the world before placing assets
Create a top-down layout or coordinate plan before bulk construction. Divide the map into named regions/districts and identify:
- Kingdom and settlement boundaries.
- Major landmarks and sightline anchors.
- Main roads, secondary streets, footpaths, gates, bridges, and crossings.
- Rivers, lakes, coastlines, banks, waterfalls, and drainage direction where relevant.
- Forests, clearings, farms, cliffs, hills, and other natural zones.
- Player spawn points, quest destinations, activity hubs, and traversal routes.

Use a consistent coordinate convention and record approximate dimensions, elevations, and orientation. Check the plan against the actual terrain; do not force a flat layout onto unsuitable slopes.

### 3. Assign each asset a reason and a location
Before placement, make a placement manifest. For each major asset or asset group record:
- Stable asset/catalog identifier.
- Region or district.
- Intended position and rotation; scale when not default.
- Placement purpose and relationship to nearby features.
- Required clearance, footprint, elevation/grounding, and access path.
- Whether placement is fixed, procedural, or provisional.

Use catalog assets first. Keep source/license information in the asset manifest separately. Use deterministic seeds and reproducible placement data for procedural decoration; never let a random scatter operation determine major geography or important structures.

### 4. Apply spatial composition rules
- **Houses/buildings:** align to street frontage or a deliberate courtyard; orient doors toward accessible paths; leave room for entrances, NPC interaction, interiors, and emergency/quest navigation.
- **Castles/forts:** place at defensible, visually legible locations that fit the map's geography; connect gates to the road network; preserve approach routes and readable silhouettes.
- **Roads/paths:** form a continuous, purposeful network connecting gates, settlements, landmarks, resources, and quest locations. Avoid disconnected segments and abrupt dead ends unless intentional.
- **Rivers/water:** follow terrain and a coherent route; maintain continuous banks and sensible transitions. Do not let roads simply terminate at water.
- **Bridges/fords:** place only at planned crossings where paths meet the waterway; ensure both ends connect to traversable ground and the bridge has safe clearance.
- **Trees/forests:** use coherent clusters, edge transitions, varied density, and navigable clearings. Keep essential routes, entrances, combat arenas, and sightlines clear.
- **Farms/orchards:** use relatively accessible, suitable ground near settlements, with field rows and service paths that make spatial sense.
- **Shops/markets:** group around central streets, plazas, gates, or other logical foot-traffic hubs; preserve circulation space.
- **Rocks/cliffs/terrain props:** anchor them to terrain and use them to reinforce landforms; avoid floating, repeated obvious patterns, or accidental path blockers.
- **NPCs/quest props:** place where their role makes sense and where players can approach, identify, and interact with them.

### 5. Validate the composition
After a small representative sample is placed, inspect it in Studio before expanding. Check:
- Objects are grounded, correctly scaled, and correctly oriented.
- No unintended intersections, floating pieces, z-fighting, or severe clipping.
- Entrances, roads, bridges, and destinations are connected and traversable.
- Player spawn-to-destination routes are understandable.
- Important landmarks are visible from intended viewpoints.
- No trees/buildings/props block critical navigation or gameplay sightlines.
- Density and negative space vary naturally; the scene is not uniformly cluttered.
- Performance remains suitable for mobile: instance count, mesh complexity, collision complexity, materials, and streaming are considered.

Use actual Studio inspection/playtests when available. If screenshots or runtime inspection are unavailable, state that the result is unverified rather than claiming visual validation.

## Hard prohibitions
- No arbitrary scatter of houses, roads, rivers, bridges, castles, or landmarks.
- No bridge that fails to connect traversable routes on both ends.
- No road network that fails to connect meaningful destinations.
- No building with an inaccessible or blocked entrance.
- No floating props or unsupported structures.
- No important geography invented in conflict with the supplied map.
- No bulk placement before a plan and sample review.
- No repeated procedural layout changes without deterministic seeds or recorded coordinates.

## Required deliverables for a world-building task
1. A concise map/region plan.
2. A placement manifest for major structures and geography.
3. A list of assumptions or unresolved map questions.
4. A sample-placement inspection result.
5. A final verification report stating what was actually inspected or tested.
