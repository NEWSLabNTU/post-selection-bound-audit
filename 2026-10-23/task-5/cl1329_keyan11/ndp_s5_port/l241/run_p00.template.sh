# NDPNet S5 p00 path probe on 241 (research 11, 2026-12-22; release RELEASE_NDP_S5_P01_20261222.md 3b9c7a55).
# Same package, same four directories, all three lanes through the outer (probe/outer_probe.py executes the unchanged
# code/outer5.py; only its child script is probe/child5.py, which stops each lane right after isolation, before any
# of the ten inputs is read; no group starts).  Then the real code/outer5.py is started once more for lane A and must
# be refused because the exit record name is taken.  Writes only under the p00 root.  Deletes nothing.
set -u
umask 077
R=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p00
ATT=E9-S5-125705-p00
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
PKG=4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
OWNER=3b9c7a551a009b82ece95b23027cdcdaef1802bf9a917d7f4ac2d48bcab12058
TGZ_SHA=__TGZ_SHA__
HORIZON_S=7200
echo "STEP gpu"
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2
AV=$(df -Pk /home | awk 'NR==2{print $4}')
echo "HOME_AVAIL_KIB $AV"
if [ "$AV" -lt 20971520 ]; then echo "STOP disk"; exit 4; fi
if [ -e "$R" ]; then echo "STOP root exists"; exit 3; fi
echo "STEP dirs"
mkdir -m 700 "$R" || { echo "STOP mkdir"; exit 3; }
mkdir -m 700 "$R/admin" "$R/restricted" "$R/restricted/packets" "$R/probe" "$R/launch"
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
echo "STEP launch $(date '+%F %T')"
for L in A B C; do
  nohup setsid nice -n 19 ionice -c3 env CUDA_VISIBLE_DEVICES= "$PY" -I -B "$R/probe/outer_probe.py" "$R" "$GSHA" "$PKG" "$L" > "$R/launch/$L.txt" 2>&1 < /dev/null &
done
for i in $(seq 1 300); do
  n=0
  for L in A B C; do [ -s "$R/admin/$L.exit.json" ] && n=$((n+1)); done
  [ $n -eq 3 ] && break
  sleep 5
done
echo "STEP results $(date '+%F %T') exits=$n"
for L in A B C; do
  echo "== LANE $L"
  echo "-- launch"; cat "$R/launch/$L.txt"
  echo "-- exit"; cat "$R/admin/$L.exit.json" 2>&1
  echo "-- child tail"; tail -c 4000 "$R/admin/$L.child.txt" 2>&1; echo
  echo "-- state"; cat "$R/admin/$L.state" 2>&1; echo
  echo "-- log"; cat "$R/admin/$L.log.jsonl" 2>&1
done
echo "STEP listing"
ls -la "$R" "$R/admin" "$R/restricted" "$R/restricted/packets"
stat -c 'DIR %a %U %n' "$R" "$R/admin" "$R/restricted" "$R/restricted/packets"
echo "STEP rerun A with the real outer5"
if [ -s "$R/admin/A.exit.json" ]; then
  H1="$(sha256sum "$R/admin/A.exit.json" "$R/admin/A.child.txt" "$R/admin/A.log.jsonl" "$R/admin/A.state")"
  env CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c3 "$PY" -I -B "$R/code/outer5.py" "$R" "$GSHA" "$PKG" A > "$R/launch/A_rerun.txt" 2>&1 < /dev/null
  echo "RERUN_RC $?"
  tail -c 1500 "$R/launch/A_rerun.txt"; echo
  H2="$(sha256sum "$R/admin/A.exit.json" "$R/admin/A.child.txt" "$R/admin/A.log.jsonl" "$R/admin/A.state")"
  if [ "$H1" = "$H2" ]; then echo "RERUN_UNCHANGED yes"; else echo "RERUN_UNCHANGED no"; fi
else
  echo "RERUN skipped: no exit record for A"
fi
echo "STEP processes"
pgrep -af "cl1330_ndp_s5_E9-S5-125705-p00" || echo "NO_PROCESS"
date '+DATE %F %T %z'
