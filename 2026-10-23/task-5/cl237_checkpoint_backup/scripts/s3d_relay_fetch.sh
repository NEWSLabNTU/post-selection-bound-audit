#!/bin/bash
# CL237 step 3 relay: fetch seed 2/3 checkpoints/ from 241 to local relay/, watchdog every 600 s.
T=/d/Codex/2026-10-23/task-5; C=$T/cl237_checkpoint_backup; SL=$T/cl131_post_seed2_tools/phase_b/ssh_log.py
BASE="835080 3722927 1108797 1192475"
O="-p -l 200000 -o BatchMode=yes -o StrictHostKeyChecking=yes"
echo "$(date -Iseconds) CL237 relay scp -p -l 200000 241 seed2/seed3 checkpoints/* -> cl237_checkpoint_backup/relay" >> $T/cl131_post_seed2_tools/phase_b/ssh_log/manual_fetch.log
(
 nice -n 19 scp $O 'thsxw@10.4.42.241:/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1/checkpoints/*' $C/relay/s20261007/ || exit 11
 nice -n 19 scp $O 'thsxw@10.4.42.241:/home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008/formal-s20261008-v1/checkpoints/*' $C/relay/s20261008/ || exit 12
) &
XP=$!
echo "$(date -Iseconds) started subshell $XP"
while kill -0 $XP 2>/dev/null; do
  for i in $(seq 60); do kill -0 $XP 2>/dev/null || break; sleep 10; done
  kill -0 $XP 2>/dev/null || break
  out=$(python $SL 10.4.42.241 --script $C/scripts/s3c_241_mon.sh --timeout 60 2>&1); echo "$out"
  for p in $BASE; do echo "$out" | grep -q "thsxw pid=$p" || { echo "WATCHDOG: baseline pid $p missing -> stopping transfer"; pkill -P $XP; kill $XP; pkill -f 'scp -p -l 200000'; exit 9; }; done
done
wait $XP; rc=$?; echo "$(date -Iseconds) fetch rc=$rc"
ls $C/relay/s20261007 | wc -l; ls $C/relay/s20261008 | wc -l
exit $rc
