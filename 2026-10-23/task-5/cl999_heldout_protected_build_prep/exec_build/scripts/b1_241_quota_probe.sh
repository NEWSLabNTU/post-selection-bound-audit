#!/bin/bash
# CL999B supplement 04 item 2, read-only on 241 (nothing is written):
#  1 fm self-test; clock; df /home; is the new rehearsal root r4 absent
#  2 the E package files the builds load (plan e_dir /home/thsxw/cl133/E): sha256 of all seven against the plan values
#  3 where Quota is defined and used; the Quota class body; every line in E that allocates, truncates, reserves or asks
#    the file system for free space
#  4 the limit and reservation fields in the writer receipt of the r3 build (h5/build_receipt.json, read-only)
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
{ echo "== 1 clock"; date '+%F %T %z'; echo "== df"; df -B1 /home 2>&1; echo "r4 exists: $([ -e "$R4" ] || [ -L "$R4" ] && echo yes || echo no)"; } | fm
echo "== 2 E package digests"
( cd "$E" && sha256sum corrected_target_gate.py external_approval_contract.py frozen_sample_expectations.py ledger_client.py \
  native_h5_ledger_adapter.py reservation_semantics_v1.py run_dynamic_autobot_sample.py 2>&1 ) | fm
echo "== 3 Quota: definitions and uses"
( cd "$E" && grep -n 'class Quota\|Quota(\|import\b.*\(reservation\|ledger\)\|^from\|^import' *.py 2>&1 | head -n 80 ) | fm
for f in "$E"/*.py; do
  if grep -q '^class Quota' "$f"; then
    echo "-- class Quota body in ${f##*/} (from its line to the next top-level class or def, at most 220 lines)"
    awk '/^class Quota/{p=1; print NR": "$0; next} p && /^(class|def) /{exit} p{print NR": "$0}' "$f" | head -n 220 | fm
  fi
done
echo "-- lines in E that allocate, truncate, reserve, sync or ask for free space"
( cd "$E" && grep -n 'fallocate\|posix_fallocate\|truncate\|ftruncate\|statvfs\|disk_usage\|reserv\|fsync\|seek(' *.py 2>&1 | head -n 120 ) | fm
echo "== 4 writer receipt of the r3 build: limit and reservation fields"
( grep -o '"[a-z_]*\(limit\|reserv\|quota\)[a-z_]*": *[0-9a-z]*' "$R3/h5/build_receipt.json" 2>&1; stat -c '%s bytes %n' "$R3/h5/build_receipt.json" "$R3/h5/0.h5" 2>&1; du -sb "$R3/h5" 2>&1 ) | fm
echo "== end $(date '+%F %T %z')"
