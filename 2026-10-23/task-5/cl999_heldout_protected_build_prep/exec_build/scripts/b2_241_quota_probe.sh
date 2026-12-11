#!/bin/bash
# CL999B supplement 04 item 2, read-only on 241 (nothing is written), follow-up to b1 (#6230):
#  1 body of tree_allocated_bytes in E native_h5_ledger_adapter.py (what the reservation ceiling is compared against)
#  2 run_dynamic_autobot_sample.py lines 378-470: the file wrapper after class Quota (how H5 writes and truncate go through Quota)
set -u
export LC_ALL=C
E=/home/thsxw/cl133/E
R3=/home/thsxw/cl999_build_rehearsal/r3
R4=/home/thsxw/cl999_build_rehearsal/r4
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
echo "== 1 tree_allocated_bytes"
( cd "$E" && sha256sum native_h5_ledger_adapter.py run_dynamic_autobot_sample.py; awk '/^def tree_allocated_bytes/{p=1; print NR": "$0; next} p && /^(class|def|[A-Za-z_])/{exit} p{print NR": "$0}' native_h5_ledger_adapter.py | head -n 60 ) 2>&1 | fm
echo "== 2 run_dynamic_autobot_sample.py 378-470"
( cd "$E" && awk 'NR>=378 && NR<=470 {print NR": "$0}' run_dynamic_autobot_sample.py ) 2>&1 | fm
echo "== end $(date '+%F %T %z')"
