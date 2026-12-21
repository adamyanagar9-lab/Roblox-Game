---
name: medieval-art-and-assets
description: Use for selecting, importing, organizing, optimizing, and visually integrating medieval fantasy meshes, trees, rocks, roads, rivers, buildings, props, materials, and textures.
---

# Medieval Art and Assets

## Asset-first rule
Search `Assets/ASSET_CATALOG.md` and `Assets/ASSET_MANIFEST.csv` first. Do not model an item from scratch if a suitable licensed asset is already available.

## Licensing gate
- Record exact creator, pack, URL, license, version/tier, and modifications.
- CC0 assets may be reused subject to the pack's stated terms; keep attribution anyway.
- Do not assume that a free download means public-domain or commercial-use permission.
- If the license is absent or unclear, link to the source but do not vendor or import it until clarified.

## Import pipeline
1. Download from the creator's official page or official source repository.
2. Keep the untouched original in an external-source staging folder; do not overwrite it.
3. Inspect mesh scale, orientation, pivots, UVs, texture references, triangle count, and material count.
4. Import a test sample into Studio; confirm mesh fidelity and texture appearance.
5. Create optimized Roblox variants only where needed; preserve originals and document changes.
6. Set collision fidelity intentionally; use simple collision proxies for complex decorative meshes.
7. Add the asset to the manifest and catalog with an in-game preview/status.

## Art direction
Bright medieval fantasy with warm timber, pale stone, saturated but controlled kingdom colors, lush greens, clear water, and readable silhouettes. Avoid mixing incompatible low-poly and realistic styles in one region.

## Mobile optimization
Prefer shared atlases, reusable meshes, limited material slots, sensible LOD/distance behavior, and restrained particle counts. Check visual quality on a lower-end mobile device before bulk placement.
