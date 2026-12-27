# Model response table, NDPNet, on 241 (research 11, 2026-12-25; coordinator order part 2; main board note c1c9e9c7).
# Label-free: reads the three NDPNet WOMD evaluation ledgers (/home/thsxw/womd_recv_v1/ndpnet) with the T1 root's
# code directory (read only), writes only the new folder /home/thsxw/cl1329_resp_r01.  One core of research 11's set.
# Deletes nothing, stops nothing, touches no MTR process and no restricted file.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
CORE_SHA=__CORE_SHA__
NDP_SHA=__NDP_SHA__
W=/home/thsxw/cl1329_resp_r01
CODE=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main
MINE="8 11 15 16 17 18 21 22"
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 10485760 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 8388608 ]; then echo "STOP memory"; exit 4; fi
ls -l /home/thsxw/womd_recv_v1/ndpnet/ | grep -v '^total' | awk '{print "LEDGER", $5, $9}'
if [ -e "$W" ]; then echo "STOP $W exists"; exit 3; fi
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
IDLE="$(paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "%s %.3f\n", substr($1,4), i/d}')"
CPU=""
for C in $MINE; do
  V=$(echo "$IDLE" | awk -v c="$C" '$1==c{print $2}')
  echo "IDLE $C $V"
  if [ -z "$CPU" ] && awk -v v="$V" 'BEGIN{exit !(v>=0.80)}'; then CPU=$C; fi
done
if [ -z "$CPU" ]; then echo "STOP no idle core of mine"; exit 6; fi
echo "CPU $CPU"
mkdir -m 700 "$W" && mkdir -m 700 "$W/ndpnet" "$W/admin" || { echo "STOP mkdir"; exit 3; }
printf '%s' '__B64_CORE__' | base64 -d > "$W/response_core.py"
printf '%s' '__B64_NDP__' | base64 -d > "$W/resp_ndp.py"
G1=$(sha256sum "$W/response_core.py" | awk '{print $1}')
G2=$(sha256sum "$W/resp_ndp.py" | awk '{print $1}')
echo "PROGRAMS $G1 $G2"
if [ "$G1" != "$CORE_SHA" ] || [ "$G2" != "$NDP_SHA" ]; then echo "STOP program digest"; exit 5; fi
printf '%s\n' "date +%s%N > \"$W/admin/start_ns\"" \
  "taskset -c $CPU \"$PY\" -I -B \"$W/resp_ndp.py\" \"$CODE\" \"$W/ndpnet\" $CORE_SHA > \"$W/admin/ndp.txt\" 2>&1" \
  "echo \$? > \"$W/admin/ndp_rc.txt\"" \
  "date +%s%N > \"$W/admin/end_ns\"" > "$W/admin/run.sh"
nohup setsid nice -n 10 $ENVV bash "$W/admin/run.sh" > "$W/admin/run.txt" 2>&1 < /dev/null &
sleep 15
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$W/resp_ndp.py" | grep -v grep | cut -c1-200
for i in $(seq 1 100); do
  if [ -s "$W/admin/end_ns" ]; then break; fi
  sleep 15
done
echo "STEP read $(date '+%F %T')"
echo "rc $(cat "$W/admin/ndp_rc.txt" 2>/dev/null)"
if [ ! -s "$W/admin/end_ns" ]; then echo "STILL_RUNNING"; fi
cat "$W/admin/ndp.txt"
date '+DATE %F %T %z'
