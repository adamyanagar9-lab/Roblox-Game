---
name: mobile-performance
description: Use when optimizing Roblox worlds and systems for Android/iOS, lower-memory devices, frame stability, streaming, mesh counts, rendering, and input/UI performance.
---

# Mobile Performance

## Profile before optimizing
Capture a baseline with the available Roblox performance tools. Record device, scene, player count, quality level, and observed frame behavior.

## World budgets
- Prefer reusable meshes and shared materials over thousands of unique Parts/materials.
- Use StreamingEnabled thoughtfully and organize large worlds into streamable regions.
- Pool frequently created objects and avoid per-frame work when event-driven updates are possible.
- Reduce expensive transparent layers, particles, lights, and shadow-casting clutter.
- Use simple collision proxies and distance-based detail where appropriate.
- Avoid large unbounded client tables and runaway event connections.

## UI and input
- Design touch-first controls and safe-area-aware layouts.
- Ensure HUD text and interaction targets remain readable on small screens.
- Test camera obstruction, thumb reach, and input conflicts.

## Report
Compare before/after measurements and state the exact test device and scene. Do not claim a performance improvement without measurement.
