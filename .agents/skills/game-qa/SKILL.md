---
name: game-qa
description: Use for reproducing bugs, testing Roblox features, validating multiplayer behavior, reviewing changes, and preventing regressions.
---

# Game QA

## Test levels
- Static: source review, type/lint checks, dependency and schema checks.
- Unit: pure logic and module-level behavior where supported.
- Integration: service interactions, remotes, persistence adapters, UI bindings.
- Runtime: Roblox Studio playtest, including server/client mode for networked features.
- Device: mobile input, UI scaling, memory/performance, and thermal behavior when hardware is available.

## Minimum scenarios
- First join, normal play, respawn, leave/rejoin, second run, and reconnect.
- Invalid, malformed, oversized, repeated, and out-of-range remote requests.
- Data save/load failure and shutdown paths where relevant.
- Two-player interactions for shared state and replication.
- Low-end mobile camera, touch controls, UI scale, and streaming.

## Bug report format
Steps to reproduce; expected result; actual result; environment; logs; severity; suspected owner; fix; regression test.

## Honesty rule
Never label a feature tested if it was only read or statically checked. List each test and its observed outcome. If Studio/MCP is unavailable, mark runtime status NOT RUN.
