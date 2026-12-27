# read-only: seed 06's later chain, seed 07's later step and chain, after seed 07's main segments
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
date '+NOW %F %T %z'
tmux ls -F '#{session_name}' | grep '^wfp7_\|^wfobs_' | tr '\n' ' '; echo
for d in waiter_s06_later s07_noise_from_ledger waiter_s07_later s06_rearm_chain s07_rearm_chain; do
  echo "== $d"; [ -d $W/$d ] || { echo ABSENT; continue; }
  grep -v '"kind": "state"' $W/$d/events.jsonl | tail -n 12 | cut -c1-700; echo "LAST $(tail -n 1 $W/$d/events.jsonl | cut -c1-500)"
  [ -e $W/$d/EXIT.json ] && echo "EXIT $d $(tr -d '\n' < $W/$d/EXIT.json | cut -c1-600)"
done
ls -d $W/sets/*/FAILED.json 2>/dev/null | sed 's/^/FAILED_FILE /'
[ -e $W/RELEASE/RELEASE_P7_S07_LATER.json ] && sha256sum $W/RELEASE/RELEASE_P7_S07_LATER.json
df -B1 --output=avail $W | tail -n 1 | sed 's/^/DISK_FREE /'
echo READ_OK
