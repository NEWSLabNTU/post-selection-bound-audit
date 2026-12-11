#!/bin/bash
# CL999B supplement 02 item 7 follow-up, read-only on 243: the 12-05 directory now has 15 entries (#6195) where the
# 12-05 record says 20 names were printed. Report only the directory's own times (when its entry list last changed)
# and its parent's, and the entry count again; no entry name, nothing under the directory is opened.
set -u
export LC_ALL=C
D=/mnt/disk1/thsxw/unitraj_av2_v1/data/cache/gate_s_pilot_v0_1/published
echo "== clock $(date '+%F %T %z')"
for p in "$D" "${D%/published}"; do
  echo "${p##*/unitraj_av2_v1/}: modify $(stat -c %y "$p"), change $(stat -c %z "$p"), birth $(stat -c %w "$p"), entries $(ls -A "$p" | wc -l)"
done
echo "== end $(date '+%F %T %z')"
