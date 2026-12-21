# Importing the Free Asset Packs

## KayKit Medieval Hexagon (automated source fetch)
From the root of this repository in a terminal with Git installed:

```bash
bash Tools/fetch-cc0-assets.sh
```

The script fetches the creator's official GitHub repository, verifies that `LICENSE.txt` exists, removes the nested `.git` metadata, and places the actual model files under `Assets/External/KayKit-Medieval-Hexagon-Pack-1.0/`. This makes them ordinary files that can be committed to this kit. Review the resulting size and GitHub limits before pushing.

## KayKit Forest Nature and Avramania
These packs are distributed from their creator pages and are not fetched by the script. Download the free tier from the official creator page, retain its included license/readme, and place it under `Assets/External/`.

- KayKit Forest Nature: https://kaylousberg.itch.io/kaykit-forest
- Avramania Free Low-Poly Medieval Collection: https://avramania.itch.io/free-collection

## After download
1. Confirm the archive's exact license and free-tier contents.
2. Keep license and readme files in the asset folder.
3. Run an import test in Roblox Studio before mass placement.
4. Add imported asset names and source metadata to `Assets/ASSET_MANIFEST.csv`.
5. Commit the files only if their size and license allow it.
