# NDPNet S5 p01, continuation in the existing root (research 11, 2026-12-22 21:1x; release 3b9c7a55).
# At 21:08 run_p01.sh built the root, unpacked the package, wrote grant5.json (8e4d6043) and stopped at its dry runs:
# started from the shell they had no thread variables, came up with 24 threads and failed the entry's single-thread
# check (diagnostic ssh_log #10563; with the environment outer5.py gives its child the dry run of lane A passed).
# This script uses the same root and grant, checks that nothing has been started or written since, runs the three dry
# runs with exactly that environment (PATH, LANG, LC_ALL, HOME, USER kept; CUDA_VISIBLE_DEVICES empty; five thread
# variables 1; working directory the root), and starts the three lanes through code/outer5.py only if all three say
# dry=ok, compiled=true and 36/36/35 configs with exit code 0.  Package bytes unchanged.  Deletes nothing.
set -u
umask 077
R=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
PKG=4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
GEXP=8e4d6043b68000b2d742c8055b9a6189373711e3fe3fd0a5a4c1b6239075a9ac
echo "STEP gpu"
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2
AV=$(df -Pk /home | awk 'NR==2{print $4}')
echo "HOME_AVAIL_KIB $AV"
if [ "$AV" -lt 20971520 ]; then echo "STOP disk"; exit 4; fi
echo "STEP state"
[ -d "$R" ] || { echo "STOP no root"; exit 3; }
cd "$R" || exit 3
GSHA=$(sha256sum "$R/grant5.json" | awk '{print $1}')
echo "GRANT $GSHA"
[ "$GSHA" = "$GEXP" ] || { echo "STOP grant changed"; exit 3; }
cat "$R/grant5.json"
FJ=$(sha256sum code/FILES.json | awk '{print $1}')
[ "$FJ" = "$PKG" ] || { echo "STOP package digest"; exit 5; }
sha256sum -c --quiet launch/SHA256SUMS && echo "SUMS_OK" || { echo "STOP sums"; exit 5; }
echo "CODE_FILES $(find code -type f | wc -l) LINKS $(find code -type l | wc -l)"
[ -z "$(ls -A "$R/admin")" ] && [ "$(ls -A "$R/restricted")" = "packets" ] && [ -z "$(ls -A "$R/restricted/packets")" ] \
  || { echo "STOP run folders not empty"; ls -A "$R/admin" "$R/restricted" "$R/restricted/packets"; exit 3; }
if pgrep -f "$R/code/" > /dev/null; then echo "STOP process present"; pgrep -af "$R/code/"; exit 3; fi
echo "EMPTY_AND_IDLE"
stat -c 'DIR %a %U %n' "$R" "$R/admin" "$R/restricted" "$R/restricted/packets"
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0 && ($1=="cpu0" || $1=="cpu1" || $1=="cpu3" || $1=="cpu23")) printf "IDLE %s %.3f\n", $1, i/d}'
echo "STEP dry $(date '+%F %T')"
for L in A B C; do
  ( nice -n 19 ionice -c3 env -i PATH="$PATH" HOME="$HOME" USER="$USER" ${LANG+LANG="$LANG"} ${LC_ALL+LC_ALL="$LC_ALL"} \
      CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
      "$PY" -I -B "$R/code/entry5.py" "$R" "$GSHA" "$PKG" "$L" --dry > "$R/launch/dry2_$L.txt" 2> "$R/launch/dry2_$L.err" < /dev/null
    echo $? > "$R/launch/dry2_$L.rc" ) &
done
wait
OK=1
for L in A B C; do
  case $L in A|B) N=36;; C) N=35;; esac
  F="$R/launch/dry2_$L.txt"
  echo "-- dry $L rc $(cat "$R/launch/dry2_$L.rc")"; cat "$F"; tail -c 2000 "$R/launch/dry2_$L.err"
  [ "$(cat "$R/launch/dry2_$L.rc")" = "0" ] || { echo "DRY_RC $L"; OK=0; }
  for pat in '"dry": "ok"' '"compiled": true' "\"configs\": $N" "\"package\": \"$PKG\"" "\"context\": \"$GSHA\"" "\"lane\": \"$L\""; do
    grep -qF "$pat" "$F" || { echo "DRY_MISS $L $pat"; OK=0; }
  done
done
ls -A "$R/admin" "$R/restricted" "$R/restricted/packets"
if [ $OK -ne 1 ]; then echo "STOP dry"; exit 8; fi
echo "DRY_OK"
echo "STEP launch $(date '+%F %T') $(date +%s%N)"
for L in A B C; do
  nohup setsid nice -n 19 ionice -c3 env CUDA_VISIBLE_DEVICES= "$PY" -I -B "$R/code/outer5.py" "$R" "$GSHA" "$PKG" "$L" > "$R/launch/$L.txt" 2>&1 < /dev/null &
done
sleep 90
echo "STEP readback $(date '+%F %T')"
ps -eo pid,ppid,psr,ni,etime,args | grep -F "$R/code/" | grep -v grep
for p in $(pgrep -f "$R/code/entry5.py"); do
  echo "CHILD $p allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) nice=$(awk '{print $19}' /proc/$p/stat) threads=$(ls /proc/$p/task | wc -l)"
done
for L in A B C; do
  echo "== LANE $L"
  head -n 4 "$R/admin/$L.log.jsonl" 2>&1
  if [ -e "$R/admin/$L.exit.json" ]; then echo "EXITED $L"; cat "$R/admin/$L.exit.json"; else echo "RUNNING $L"; fi
  echo "-- launch"; cat "$R/launch/$L.txt"
done
ls -la "$R/admin" "$R/restricted" "$R/restricted/packets"
date '+DATE %F %T %z'
