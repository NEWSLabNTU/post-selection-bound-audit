# my own programs of this task go to the cores 8-23; S5 is bound to 0, 1 and 3 and is only looked at
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
S="2099191 2099192 2099193"
share() { for p in $S; do awk '{print $14+$15}' /proc/$p/stat; done > /dev/shm/cl1341_a; sleep $1; for p in $S; do awk '{print $14+$15}' /proc/$p/stat; done | paste -d' ' /dev/shm/cl1341_a - | awk -v t=$1 '{s=s" "($2-$1)/t} END{print "S5 processor %" s}'; }
date '+%F %T'; share 10
mine=$(pgrep -u "$(id -u)" -f 'cl1341_first_read_b03|cl1341_transfer_code|receive241_r4|probe/run.sh|tmux -L cl1341'; for q in $(pgrep -u "$(id -u)" -f 'probe/run.sh'); do pgrep -P $q; done)
for q in $(echo $mine | tr ' ' '\n' | sort -un); do
  case " $S $$ " in *" $q "*) continue;; esac
  taskset -apc 8-23 $q > /dev/null 2>&1 && echo "$q $(tr '\0' ' ' < /proc/$q/cmdline | cut -c1-110)"
done
date '+%F %T'; share 10; share 10
for p in $S; do echo "$p cores $(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status)"; done
