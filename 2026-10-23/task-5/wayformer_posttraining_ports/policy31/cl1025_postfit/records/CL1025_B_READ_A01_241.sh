#!/usr/bin/env bash
set -eu
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
d=/home/thsxw/cl788/wayformer_nuplan_postfit_cl1025/blindfit_wf_a01
test -f "$d/RUN.log"
tail -n 42 "$d/RUN.log"
for sub in full/full_s06 full/full_s07 full/full_s08; do
 case "$sub" in full/full_s06) tag=full_s06;; full/full_s07) tag=full_s07;; *) tag=full_s08;; esac
 f="$d/$sub/$tag.time"
 if test -s "$f"; then printf 'MEASUREMENT %s\n' "$tag"; cat "$f"; fi
done
ps -p 2257079 -o pid=,stat=,etime=,nice=,args= || true
