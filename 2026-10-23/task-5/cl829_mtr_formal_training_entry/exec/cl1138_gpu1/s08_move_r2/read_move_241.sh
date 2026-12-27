# CL1154 section 2, reading only, on 241: the finished run of seed 06 (its times) and the state of the run of seed 08.
R=/home/thsxw/mtr_formal_241/cl1138_gpu1
[ -f $R/run_s06/queue.log ] && grep -E ' ZQ_(CLAIMED|NO_ROW|DONE|STOP) |^RUN_241_END' $R/run_s06/queue.log | cut -c1-300 | sed 's/^/ZQ /'
for w in gpu0 gpu1b; do [ -f $R/run_s06_$w/queue.log ] && grep -E ' ZQ_(CLAIMED|NO_ROW|DONE|STOP) |^RUN_241_' $R/run_s06_$w/queue.log | cut -c1-300 | sed "s/^/ZQ_$w /"; done
[ -f $R/s08/wait.log ] && tail -n 5 $R/s08/wait.log | cut -c1-400 | sed 's/^/WAIT08 /'
[ -f $R/s08/run_s08/queue.log ] && cut -c1-500 $R/s08/run_s08/queue.log | sed 's/^/RUN08 /'
[ -f $R/s08/ROWS_S08.json ] && echo "ROWS08 $(sha256sum < $R/s08/ROWS_S08.json | cut -d' ' -f1)"
echo "NOW08 $(date +%s)"; echo "READ_END $(date -Iseconds)"
