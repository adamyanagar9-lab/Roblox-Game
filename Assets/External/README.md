# External Asset Staging

Large third-party model packs are fetched from their official source into this folder when needed. Keep each pack's original README and license with its files. Do not commit a downloaded pack until checking repository size, Git LFS needs, and the exact license/tier.

Run `bash Tools/fetch-cc0-assets.sh` from this repository to fetch the official KayKit Medieval Hexagon source repository into this folder. Other packs are listed in `../ASSET_CATALOG.md` and currently require download from their official creator pages.
