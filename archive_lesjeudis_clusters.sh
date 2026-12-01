#!/bin/bash
# Move the Lesjeudis cluster outputs of the 2024-08..2025-09 corpus into an archive folder, so the re-clustering of the
# extended corpus (to 2026-03) cannot overwrite them. Run from the project root (deglobalization_labour).
# Usage:  bash archive_lesjeudis_clusters.sh          -> lists what would move (nothing is changed)
#         bash archive_lesjeudis_clusters.sh --go     -> moves the files
set -u
ARCH="archive/lesjeudis_2024-08_2025-09"
files=$(ls data/cluster/*lesjeudis* docs/*lesjeudis* 2>/dev/null | grep -v "^archive/" | grep -v "titles_lesjeudis")
if [ -z "$files" ]; then echo "no Lesjeudis cluster files found"; exit 0; fi
echo "$files"
echo "-- $(echo "$files" | wc -l | tr -d ' ') files; titles_lesjeudis.* and data/tagged are left where they are"
if [ "${1:-}" != "--go" ]; then echo "dry run: add --go to move them to $ARCH/"; exit 0; fi
mkdir -p "$ARCH/data_cluster" "$ARCH/docs"
for f in $files; do
  case "$f" in
    data/cluster/*) mv "$f" "$ARCH/data_cluster/";;
    docs/*) mv "$f" "$ARCH/docs/";;
  esac
done
echo "moved to $ARCH/"
ls -R "$ARCH" | head -60
