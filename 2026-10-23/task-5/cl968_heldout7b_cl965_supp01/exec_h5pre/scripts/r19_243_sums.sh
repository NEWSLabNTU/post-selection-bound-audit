#!/bin/bash
# CL968 supplement 07, round 19 on 243 (read-only, inside cl968_rehearsal/ only). Source-side digests of the input that
# item 1 names: supplement 06's out_h0_a/ (55 scene files plus dataset_summary.pkl and dataset_mapping.pkl). These sums
# become the per-file digests that the 241 job checks after the pull (item 2) and the sha256 column of the 55-row
# manifest the CL133 driver reads. Also: top-level listing, file counts, files newer than pass A's convert_end marker
# (expected 0 outside .runtime), and the mapping's value counts read with the convert env's python (no writes, -I -B).
# No archive member is opened; no split list is opened. Every output line passes fm after an on-server self-test.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl968_rehearsal
O=$R/out_h0_a
CP=$P/env/miniforge3/envs/convert_nuplan/bin/python
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1; echo "== load"; cat /proc/loadavg; } | fm
{ echo "== out_h0_a top level"; ls -la --time-style=full-iso "$O/"
  echo "== counts: scenarios/*.pkl $(ls "$O/scenarios/" | grep -c '\.pkl$'); scenarios/ entries $(ls -A "$O/scenarios/" | wc -l)"
  echo "== files outside .runtime: $(find "$O" -path "$O/.runtime" -prune -o -type f -print | wc -l)"
  echo "== files outside .runtime newer than run06/convert_end_a.txt: $(find "$O" -path "$O/.runtime" -prune -o -type f -newer "$R/run06/convert_end_a.txt" -print | wc -l)"
  echo "== bytes: $(cd "$O" && du -cb dataset_summary.pkl dataset_mapping.pkl scenarios/*.pkl | tail -1)"
  echo "== mapping values (count by value) and size"
  nice -n 19 "$CP" -I -B - "$O/dataset_mapping.pkl" <<'PYEOF'
import collections, pickle, sys
m = pickle.load(open(sys.argv[1], 'rb'))
print('mapping type', type(m).__name__, 'entries', len(m))
print('values', dict(collections.Counter(m.values())))
print('keys all sd_nuplan_v1.1_*.pkl', all(str(k).startswith('sd_nuplan_v1.1_') and str(k).endswith('.pkl') for k in m))
PYEOF
  echo "== SUMS BEGIN"
  (cd "$O" && nice -n 19 ionice -c2 -n7 sha256sum dataset_summary.pkl dataset_mapping.pkl scenarios/*.pkl)
  echo "== SUMS END"
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
