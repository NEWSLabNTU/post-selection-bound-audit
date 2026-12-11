#!/bin/bash
# File list + size + mtime of the local data / cache / project directories this audit reads. $1 = pre | post
OUT="$(dirname "$(readlink -f "$0")")/snapshots"; cd "$HOME"
nice -n 19 find "Wayformer-Nuplan-dataset/nuplan-v1.1/mini" "Wayformer-NuPlan-master (1)" real-Skillformer real-Skillformer-master \( -type f -o -type d \) -printf '%p\t%y\t%s\t%T@\n' 2>/dev/null | LC_ALL=C sort > "$OUT/local_$1.tsv"
wc -l "$OUT/local_$1.tsv"; sha256sum "$OUT/local_$1.tsv"
