#!/bin/bash
# CL999D step 1, walk part 1 (read-only on 241): GPU use, free space, the dev formal cache and the three dev formal
# ledgers (headers, index line counts, status counts), the three CL965 bindings' input fields, where the CL131 package
# copies live and their digests, the production-root layout (names only, root path replaced by <ROOT>), and any command
# or log files beside the formal outputs. Writes nothing. Output passes the name filter (protected words dropped,
# recording ids masked).
set -u
export LC_ALL=C
R=/home/thsxw/cl999_heldout_build
B=/home/thsxw/cl131
RETRY=$B/cl965_apply_entry/stage1_r2_retry/input
fm() { sed "s#$R#<ROOT>#g" | awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test (synthetic token); abort unless masked"
ST=$(printf "x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\n$R/run/x\n" | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'<ROOT>/run/x'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
{
echo "== clock $(date '+%F %T %z')"
echo "== gpus (index, util %, mem used MiB, mem total MiB)"
nvidia-smi --query-gpu=index,utilization.gpu,memory.used,memory.total --format=csv,noheader
echo "== compute processes per gpu uuid"
nvidia-smi --query-gpu=index,uuid --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,used_memory --format=csv,noheader
echo "== load $(cat /proc/loadavg)"
df -B1 /home
echo "== write target exists: $([ -e /home/thsxw/cl999_ho7b_decision ] && echo yes || echo no)"
for s in 20261006 20261007 20261008; do echo "== ls formal_s$s"; ls -la "$B/formal_s$s"; done
C=$B/formal_s20261007/cache_v2
echo "== cache_v2 top"; ls -la "$C" | head -20
echo "== cache_v2 HEADER.json"; cat "$C/HEADER.json"; echo
( cd "$C" && sha256sum HEADER.json WINDOWS.jsonl )
echo "WINDOWS.jsonl lines $(wc -l < "$C/WINDOWS.jsonl")"
echo "-- status counts"; grep -o '"status":"[a-z_0-9]*"' "$C/WINDOWS.jsonl" | sort | uniq -c
echo "-- w/ files $(ls "$C/w" | wc -l)"
for s in 20261006 20261007 20261008; do
  L=$B/formal_s$s/ledger
  echo "== ledger $s"; ls -la "$L" | head -12
  cat "$L/HEADER.json"; echo
  ( cd "$L" && sha256sum HEADER.json LEDGER.jsonl )
  echo "LEDGER.jsonl lines $(wc -l < "$L/LEDGER.jsonl")"
done
echo "== binding input fields"
for s in 20261006 20261007 20261008; do echo "-- binding_$s.json"; sha256sum "$RETRY/binding_$s.json"
  grep -E '"(cache_dir|cache_header_sha256|cache_windows_sha256|checkpoint_filename|checkpoint_sha256|ledger_batch_size|ledger_dir|ledger_header_sha256|ledger_index_sha256|split|tools_sha256|device|cuda|torch|numpy|cublas_workspace_config|threads)"' "$RETRY/binding_$s.json"; done
echo "== cl131 package copies (cache_build.py) under $B, depth 6"
find "$B" -maxdepth 6 -name cache_build.py -printf '%p\n' 2>/dev/null | head -40
echo "== command, script and log files beside the formal outputs (depth 2)"
for s in 20261006 20261007 20261008; do find "$B/formal_s$s" -maxdepth 2 -type f \( -name '*.sh' -o -name '*.log' -o -name '*.txt' -o -name '*.out' -o -name '*.err' -o -name '*.cmd' -o -name '*.json' -o -name '*.py' \) -not -path '*/w/*' -printf '%p %s %TY-%Tm-%Td %TH:%TM\n' 2>/dev/null | head -60; done
echo "== production root layout (names only, depth 2; the scenes dir is counted, not listed)"
ls -la "$R"
for d in "$R"/*/; do n=$(ls "$d" | wc -l); echo "-- $d entries $n"; [ "$n" -le 80 ] && ls -la "$d"; done
echo "== unitraj env dir"
ls -la /mnt/evo/thsxw/unitraj_av2_v1/env 2>&1 | head -30
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
