# read-only: seed 07's steps, its two main segments, the hand-over, the state of seed 06's chain
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
date '+NOW %F %T %z'
tmux ls -F '#{session_name} created #{t:session_created}' | grep '^wfp7_\|^wfobs_'
for d in s07_main_first_1_pause s07_main_first_2_start s07_main_first_3_resume s07_noise_from_ledger waiter_s07 handover_s07_main waiter_s07_main; do
  echo "== $d"; [ -d $W/$d ] || { echo ABSENT; continue; }
  grep -v '"kind": "state"' $W/$d/events.jsonl | cut -c1-700; echo "LAST $(tail -n 1 $W/$d/events.jsonl | cut -c1-500)"
  [ -e $W/$d/EXIT.json ] && echo "EXIT $d $(tr -d '\n' < $W/$d/EXIT.json | cut -c1-600)"
done
echo "== chain 06"; tail -n 3 $W/waiter_s06_later/events.jsonl | cut -c1-500
ls -d $W/sets/s07_*/FAILED.json 2>/dev/null | sed 's/^/FAILED_FILE /'
for d in $W/sets/s07_*; do [ -d $d ] && echo "SET $(basename $d) $(du -sB1 $d | cut -f1) $(ls $d | grep -c .)"; done
ls $W/RELEASE
df -B1 --output=avail $W | tail -n 1 | sed 's/^/DISK_FREE /'
echo READ_OK
