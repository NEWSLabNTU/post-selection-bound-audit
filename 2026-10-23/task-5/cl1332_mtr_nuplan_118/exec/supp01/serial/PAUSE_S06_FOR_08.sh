nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# writes the pause marks of seed 06; a running part is finished and kept, the next one does not start
F=/home/thsxw/mtr_eval_118_20261212/prod_r1/cause_full_s06
[ "$(hostname)" = newslab-118-server ] || exit 1
cd $F || exit 1
if cat RUN_r2.log RUN_r3.log 2> /dev/null | grep -q 'CAUSE_END s06 JUDGE_EXIT'; then echo NOTHING_TO_PAUSE; exit 0; fi
for m in STOP_AFTER_PART_r2 $([ -f run_r3.sh ] && echo STOP_AFTER_PART_r3); do test -e $m || echo "coordinator 2026-12-24: seed 08 first" > $m; done
ls -la STOP_AFTER_PART_r*
tail -n 3 AFTER07.log
for f in RUN_r2.log RUN_r3.log; do [ -f $f ] && echo "-- $f" && tail -n 3 $f; done
echo PAUSE_DONE
