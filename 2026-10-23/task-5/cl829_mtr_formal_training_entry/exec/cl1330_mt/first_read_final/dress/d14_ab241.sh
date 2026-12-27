# does my reading of the disk slow S5, once my programs are off its cores? 20 s without, 20 s with direct reading of a ledger of my own at full speed, three times. Nothing is written but three small lists in /dev/shm
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
S="2099191 2099192 2099193"
date '+%F %T'; ls /home/thsxw/cl1341_first_read_b03/probe/FINISHED 2>&1 | tail -1; uptime
L=$(ls -d /home/thsxw/cl1341_mtr_ledgers_from139_20261223/*/ | grep -v admin | head -1); echo "$L"
find "$L" -type f -size +5M | head -900 > /dev/shm/cl1341_files; wc -l < /dev/shm/cl1341_files
t() { for p in $S; do awk '{print $14+$15}' /proc/$p/stat; done; awk '$3=="sdb"{print $6}' /proc/diskstats; for p in $S; do awk '/^nonvol/{print $2}' /proc/$p/status; done; }
block() { t > /dev/shm/cl1341_a; s=$(date +%s.%N); sleep 20; e=$(date +%s.%N); t | paste -d' ' /dev/shm/cl1341_a - | awk -v n="$1" -v d=$(echo "$e $s" | awk '{print $1-$2}') '{x[NR]=($2-$1)/d} END{printf "%s S5 processor %% %.0f %.0f %.0f  disk read MB/s %.0f  forced switches/s %.0f %.0f %.0f\n",n,x[1],x[2],x[3],x[4]*512/1e6,x[5],x[6],x[7]}'; }
k=0
for i in 1 2 3; do
  block "without"
  tail -n +$((k*300+1)) /dev/shm/cl1341_files | head -300 > /dev/shm/cl1341_f$i; k=$((k+1))
  taskset -c 12 nice -n 19 timeout 21 xargs -a /dev/shm/cl1341_f$i -d '\n' -I{} dd if={} of=/dev/null bs=4M iflag=direct status=none 2>/dev/null &
  block "reading"
  wait
done
uptime
