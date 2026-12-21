#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="$ROOT/Assets/External/KayKit-Medieval-Hexagon-Pack-1.0"
TMP="$ROOT/Assets/External/.kaykit-download-tmp"
REPO="https://github.com/KayKit-Game-Assets/KayKit-Medieval-Hexagon-Pack-1.0.git"

mkdir -p "$ROOT/Assets/External"
if [ -e "$DEST" ]; then
  echo "Refusing to overwrite existing folder: $DEST"
  echo "Inspect it, then move it aside manually if you want a fresh import."
  exit 1
fi
rm -rf "$TMP"
trap 'rm -rf "$TMP"' EXIT

git clone --depth 1 "$REPO" "$TMP"
if [ ! -f "$TMP/LICENSE.txt" ]; then
  echo "Expected LICENSE.txt was not found. Do not import this checkout until its license is verified."
  exit 2
fi

# Remove the source repository metadata so the downloaded model files become
# ordinary files in this kit and can be committed to the private asset library.
rm -rf "$TMP/.git"
mv "$TMP" "$DEST"
trap - EXIT

echo "Imported official KayKit Medieval Hexagon source files into: $DEST"
echo "Keep LICENSE.txt and README.md with the assets."
echo "Review file sizes and GitHub limits before committing the pack."
echo "Next: import a small sample into Roblox Studio and record assets in Assets/ASSET_MANIFEST.csv."
