nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# owner, 12-24 ~10:49: my processes on 9,10,12,13,14,19,20,23; NDPNet has 8,11,15,16,17,18,21,22. Only the processes of the look before, each checked again to be mine.
W=9,10,12,13,14,19,20,23
taskset -pc $W $$ > /dev/null
date '+%F %T'
mine() { c=$(tr '\0' ' ' < /proc/$1/cmdline 2>/dev/null) || return 1; w=$(readlink /proc/$1/cwd 2>/dev/null)
  case "$c" in *cl1341*|*mtr_womd_label_free_4*) ;; *) return 1;; esac
  case "$w" in /home/thsxw/mtr_womd_label_free_4|/home/thsxw/mtr_womd_first_read_4/code|/home/thsxw/cl1341_transfer_code) ;; *) return 1;; esac
  [ "$(stat -c %u /proc/$1)" = "$(id -u)" ]; }
for p in 4141474 4141475 4141477 4141478 343578 344395 344446 344611 338878 3774967 990287 990289 990290; do
  if mine $p; then b=$(taskset -cp $p | sed 's/.*: //'); taskset -apc $W $p > /dev/null; echo "$p rc $? before $b"; else echo "$p not there or not mine: left alone"; fi
done
echo "== read back, every process of mine, every thread"
for d in /proc/[0-9]*; do
  p=${d#/proc/}; [ "$p" = "$$" ] && continue
  mine $p || continue
  echo "$p | $(taskset -acp $p | sed 's/.*: //' | sort | uniq -c | tr '\n' ';') | now on core $(ps -o psr= -p $p | tr -d ' ') | $(tr '\0' ' ' < $d/cmdline | grep -o 'prelabel41.py\|parent41.py\|chain241.sh\|govern241_r3.py [^ ]*\|receive241.py\|^tee\|^tmux\|^sh -c' | tr '\n' ' ')"
done
echo "== S5, only read"; for p in 2099191 2099192 2099193; do taskset -cp $p; done
echo "== the pass"; tail -n 1 /home/thsxw/mtr_womd_label_free_4/chain.txt | cut -c1-200; tail -n 2 /home/thsxw/mtr_womd_label_free_4/govern.log; tail -n 2 /home/thsxw/cl1341_transfer_code/govern_r3.log
for p in 344395 344446 344611; do echo "$p $(ps -o etime=,time= -p $p) $(grep -E '^read_bytes|^rchar' /proc/$p/io | tr '\n' ' ')"; done
