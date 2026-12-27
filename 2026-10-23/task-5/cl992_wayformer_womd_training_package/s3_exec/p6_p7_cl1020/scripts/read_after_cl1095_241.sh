# read-only: after the two CL1095 sends: sessions, the pids of both re-arm programs and the running set, seals of all sets with their times, exits
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
date '+NOW %F %T %z'
tmux ls -F '#{session_name} #{session_created}' | grep -E '^(wfp7_|wfobs_)'
for p in 3667783 3674238 3597348; do [ -d /proc/$p ] && echo "LIVE $p $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-260)" || echo "GONE $p"; done
for d in s06_rearm_chain s07_rearm_chain waiter_s06_later waiter_s07_later; do
  echo "== $d exit: $([ -e $W/$d/EXIT.json ] && tr -d '\n' < $W/$d/EXIT.json | cut -c1-300 || echo none)"; tail -n 2 $W/$d/events.jsonl | cut -c1-400; done
for f in $W/sets/s06_*/SEAL.json $W/sets/s07_*/SEAL.json; do [ -e $f ] && echo "SEAL $(stat -c '%y %a' $f | cut -c1-19,36-) $(sha256sum $f | cut -c1-64) $(basename $(dirname $f))"; done
ls -d $W/sets/*/FAILED.json 2>/dev/null | sed 's/^/FAILED_FILE /'
ls -d $W/*.failed_* $W/*.stopped_* $W/sets/*.failed_* 2>/dev/null | sed 's/^/MOVED_ASIDE /'
sha256sum $W/RELEASE/RELEASE_P7_S07_LATER.json
df -B1 --output=avail $W | tail -n 1 | sed 's/^/DISK_FREE /'; du -sb $W/sets/s07_zero_gates | cut -f1
echo READ_OK
