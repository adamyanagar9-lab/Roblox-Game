# Wizard Duels — Roblox Game

A lightweight, mobile-conscious Roblox starter place with a central spawn hub and three compact 1v1 dueling arenas.

## Project

- Built with [Rojo](https://rojo.space/).
- Arena geometry is generated at runtime with anchored, low-part-count primitives.
- No external assets or paid services are required.

## Publish

1. Add a GitHub Actions repository secret named `ROBLOX_API_KEY` containing your Roblox Open Cloud API key. Never commit the key to this repository.
2. Open **Actions → Build and publish Roblox place → Run workflow**.
3. The workflow builds `game.rbxlx` with Rojo and uploads it to the configured Roblox place.

Target Universe ID: `3841340739`
Target Place ID: `10576691103`

The API key must have the `universe:publish` permission for this experience. Publishing replaces the selected place's currently published version.
