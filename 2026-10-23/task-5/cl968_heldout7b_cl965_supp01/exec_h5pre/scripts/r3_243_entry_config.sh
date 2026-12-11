#!/bin/bash
# CL968 H5 host precheck, round 3 on 243 (read-only). Supplement 01 (eeca5674) section 2 items 1-2.
# Reads, by file name, the small config/log/report files of the dev conversion runtime dir (names known from
# round 1, ssh_log #5863), lists the two code dirs named in the supplement non-recursively, and searches their
# text files for raw-data root / interpreter strings. No directory walk outside these named dirs; no writes.
# Name filter (supplement 01 section 3), applied to every output line by fm():
#   - a line containing a protected word is dropped and counted;
#   - any recording-shaped token YYYY.MM.DD.HH.MM.SS_veh-N is replaced by <REC> and the line is counted.
# The cbound lists under lists/ are not printed (they hold recording ids).
# Timeouts: small files and two code dirs; 30-120 s is a wide margin; a timeout prints rc 124, not retried.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
C=$P/runtime/task_D_dev_conversion_2026-10-23_v1
R=$P/code/task_D_dev_runner_v1_0
Q=$P/code/task_D_continuation_v0_27
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
show() { echo "-- $1"; stat -c '%s bytes, mtime %y' "$1" 2>&1; sha256sum "$1" 2>&1; timeout 30 head -c 40000 "$1" 2>&1 | fm; echo "-- [end $1]"; }

echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac

echo "== clock"; date '+%F %T %z'
echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader
echo "== free -g"; free -g

echo "== runtime dev conversion dir: small files by name (round 1 list), lists/*.cbound.json excluded"
for f in bind_lists.pid scheduler.pid smoke.pid smoke_v2.pid smoke_v2_validation.pid smoke_v2_validation_v0_2.pid task_a_ego_smoke.pid \
         smoke_reservation.json smoke_v2_reservation.json task_E_scenes_reservation.json \
         ledger_before_smoke.json ledger_before_smoke_v2.json ledger_after_smoke_v2.json ledger_before_task_E_scenes.json \
         reports/smoke_v2_validation.json reports/smoke_v2_validation_v0_2.json reports/task_a_ego_smoke.json \
         logs/bind_lists.stdout.log logs/smoke.stderr.log logs/smoke_v2.stdout.log logs/smoke_v2_validation.stderr.log \
         logs/smoke_v2_validation_v0_2.stderr.log logs/task_a_ego_smoke.stderr.log; do
  show "$C/$f"
done

for K in "$R" "$Q"; do
  echo "== code dir $K (non-recursive listing)"
  timeout 30 ls -la --time-style=+%F_%T "$K" 2>&1 | fm
  echo "-- sha256 of top-level files"; (cd "$K" && timeout 60 find . -maxdepth 1 -type f -print0 | sort -z | xargs -0 -r sha256sum | fm)
  echo "-- root / interpreter strings in text files (grep -rI, first 300 lines)"
  (cd "$K" && timeout 120 nice -n 19 grep -rInE --include='*.py' --include='*.json' --include='*.sh' --include='*.yaml' --include='*.yml' --include='*.toml' --include='*.cfg' --include='*.txt' \
     'nuplan_root|NUPLAN_DATA_ROOT|NUPLAN_DB|data_root|raw_root|db_root|db_dir|data/cache|extracted|/data/raw|\.db\b|sqlite|"python"|sys\.executable|PY=|bin/python' . 2>&1 | head -n 300 | fm)
done
echo "== end $(date '+%F %T %z')"
