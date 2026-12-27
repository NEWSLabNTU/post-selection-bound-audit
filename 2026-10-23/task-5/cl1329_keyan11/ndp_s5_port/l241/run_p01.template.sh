# NDPNet S5 new number E9-S5-125705-p01 on 241 (research 11, 2026-12-22; release RELEASE_NDP_S5_P01_20261222.md
# 3b9c7a55, owner order b8211974).  Runs only if the p00 probe passed.  Builds the root and the four directories,
# unpacks and checks the package, picks three idle cores away from a02, writes grant5.json (owner_sha256 = the release
# digest, end = now + 64 h), lists the four directories, runs the three dry runs, and starts the three lanes through
# code/outer5.py only if every dry run says dry=ok, compiled=true and 36/36/35 configs.  Deletes nothing.
set -u
umask 077
R=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
P00=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p00
ATT=E9-S5-125705-p01
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
PKG=4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
OWNER=3b9c7a551a009b82ece95b23027cdcdaef1802bf9a917d7f4ac2d48bcab12058
TGZ_SHA=__TGZ_SHA__
HORIZON_S=230400
echo "STEP gpu"
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2
AV=$(df -Pk /home | awk 'NR==2{print $4}')
echo "HOME_AVAIL_KIB $AV"
if [ "$AV" -lt 20971520 ]; then echo "STOP disk"; exit 4; fi
echo "STEP p00 gate"
for L in A B C; do
  grep -qF '"rc": 7' "$P00/admin/$L.exit.json" 2>/dev/null || { echo "STOP p00 lane $L not 7"; exit 7; }
done
grep -qF 'FileExistsError' "$P00/launch/A_rerun.txt" 2>/dev/null || { echo "STOP p00 rerun not refused"; exit 7; }
echo "P00_OK"
if [ -e "$R" ]; then echo "STOP root exists"; exit 3; fi
echo "STEP dirs"
mkdir -m 700 "$R" || { echo "STOP mkdir"; exit 3; }
mkdir -m 700 "$R/admin" "$R/restricted" "$R/restricted/packets" "$R/launch"
echo "STEP unpack"
B64='__B64__'
printf '%s' "$B64" | base64 -d > "$R/launch/pkg.tgz"
GOT=$(sha256sum "$R/launch/pkg.tgz" | awk '{print $1}')
echo "TGZ $GOT"
if [ "$GOT" != "$TGZ_SHA" ]; then echo "STOP tgz digest"; exit 5; fi
tar -xzf "$R/launch/pkg.tgz" -C "$R" --no-same-owner --no-same-permissions
cd "$R" || exit 5
FJ=$(sha256sum code/FILES.json | awk '{print $1}')
echo "FILES_JSON $FJ"
if [ "$FJ" != "$PKG" ]; then echo "STOP package digest"; exit 5; fi
sha256sum -c --quiet launch/SHA256SUMS && echo "SUMS_OK" || { echo "STOP sums"; exit 5; }
echo "CODE_FILES $(find code -type f | wc -l) LINKS $(find code -type l | wc -l)"
echo "STEP cpus"
EXCL=""
if [ -r /proc/457032/status ]; then
  AL="$(awk '/Cpus_allowed_list/{print $2}' /proc/457032/status)"
  EXP="$(echo "$AL" | tr ',' '\n' | awk -F- '{if (NF==2) {for (i=$1; i<=$2; i++) print i} else print $1}')"
  if [ "$(echo "$EXP" | wc -l)" -le 4 ]; then EXCL="$EXP"; else EXCL="$(ps -o psr= -p 457032 | tr -d ' ')"; fi
  echo "A02 allowed=$AL psr=$(ps -o psr= -p 457032 | tr -d ' ')"
fi
echo "EXCLUDE $(echo $EXCL)"
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
IDLE="$(paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "%s %.3f\n", substr($1,4), i/d}')"
echo "$IDLE" | awk '{printf "IDLE %s %s\n", $1, $2}'
CHOSEN="$(echo "$IDLE" | awk -v ex=" $(echo $EXCL) " '{ if (index(ex, " " $1 " ") == 0 && $2 >= 0.80) print }' | sort -k2,2nr -k1,1n | head -3 | awk '{print $1}')"
set -- $CHOSEN
if [ $# -ne 3 ]; then echo "STOP fewer than three idle cores"; exit 6; fi
CA=$1; CB=$2; CC=$3
echo "CPUS A=$CA B=$CB C=$CC"
echo "STEP grant"
END=$(( $(date +%s%N) + HORIZON_S * 1000000000 ))
printf '{"attempt": "%s", "cpus": {"A": %d, "B": %d, "C": %d}, "end_ns": %s, "eps": 1e-06, "factor_permille": 1250, "lanes": {"A": [1, 4, 5, 6, 7, 8, 9], "B": [2, 10, 11, 12, 13, 14, 15], "C": [3, 16, 17, 18, 19, 0]}, "limit_s": 230400, "owner_sha256": "%s", "package_sha256": "%s", "root": "%s", "tail_s": 7200, "worker_bytes": 21474836480}\n' \
  "$ATT" "$CA" "$CB" "$CC" "$END" "$OWNER" "$PKG" "$R" > "$R/grant5.json"
GSHA=$(sha256sum "$R/grant5.json" | awk '{print $1}')
cat "$R/grant5.json"
echo "GRANT $GSHA"
stat -c 'DIR %a %U %n' "$R" "$R/admin" "$R/restricted" "$R/restricted/packets"
echo "STEP dry $(date '+%F %T')"
for L in A B C; do
  env CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c3 "$PY" -I -B "$R/code/entry5.py" "$R" "$GSHA" "$PKG" "$L" --dry > "$R/launch/dry_$L.txt" 2> "$R/launch/dry_$L.err" < /dev/null &
done
wait
OK=1
for L in A B C; do
  case $L in A|B) N=36;; C) N=35;; esac
  F="$R/launch/dry_$L.txt"
  echo "-- dry $L"; cat "$F"; tail -c 2000 "$R/launch/dry_$L.err"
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
  echo "CHILD $p $(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) $(cat /proc/$p/stat | awk '{print $19}')"
done
for L in A B C; do
  echo "== LANE $L"
  head -n 4 "$R/admin/$L.log.jsonl" 2>&1
  if [ -e "$R/admin/$L.exit.json" ]; then echo "EXITED $L"; cat "$R/admin/$L.exit.json"; else echo "RUNNING $L"; fi
  echo "-- launch"; cat "$R/launch/$L.txt"
done
ls -la "$R/admin" "$R/restricted" "$R/restricted/packets"
date '+DATE %F %T %z'
