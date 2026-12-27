# One rehearsal dry run (--dry) of the NDPNet T1 original side on the release's fixed cores (research 11, 2026-12-24;
# coordinator acceptance ORDER_TONGCHOU_ACCEPT_DRY_10A_20261224.md item 1: rehearsal number, kit05, 32 GiB, cores
# 8 11 15 16 17 18 21 22, dry only; the printed numeric inventory digest must equal aad37f41...).  New attempt r10 (r09
# stays the name of the never-started rule-stop successor of r08).  Setup as the r08 supervisor (sup_t1s8_01.sh setup and
# session): archives copied from r08's launch folder, digests checked, unpacked, addendum present; session with the
# fixed cores, rehearsal fakes, 32 GiB; one dry run under the production interpreter.  No refusal starts, no chain, no
# S5 measure (a few minutes, nice 19, idle I/O); the S5 lanes and the processes on the 8 cores are only listed before
# and after.  Writes only the new root.  Deletes nothing, signals nothing.  Reads no label, no truth, no locator file.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
P01=4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
KIT=ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6
P01_TGZ=b35037e94d2237af583270f725ebd439b8bf3bc2994a4b4b3a96ca06abb68e10
KIT_TGZ=ae411dcf1cb14fd26d13a003be674733e6b5f04f33efb26c3205e3c36b3d4294
EXPECT=aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880
A=NDPNet-T1-REHEARSAL-r10
R=/home/thsxw/cl1330_ndp_t1_$A
R8=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r08
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
ADD=tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
CS='[8, 11, 15, 16, 17, 18, 21, 22]'
CORES='8 11 15 16 17 18 21 22'
WB=34359738368
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
say() { echo "$(date '+%F %T') $*"; }
listing() {   # $1 tag: S5 lanes (cores 0 1 3) and every process now on one of the 8 cores
  say "$1 LOAD $(cut -d' ' -f1-3 /proc/loadavg)"
  ps -eo pid,user,psr,ni,pcpu,comm --no-headers | awk -v t="$1" -v c="$CORES" '
    BEGIN { n = split(c, a, " "); for (i = 1; i <= n; i++) want[a[i]] = 1 }
    ($3 == 0 || $3 == 1 || $3 == 3) && $2 == "thsxw" && $6 == "python" { print t, "S5CORE", $0 }
    ($3 in want) && $5 > 1.0 { print t, "ON8", $0 }'
}
say "DRY10 start $A"
if [ -e "$RF" ]; then say "STOP real root exists"; exit 3; fi
if [ -e "$R" ]; then say "STOP root exists $R"; exit 3; fi
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
say "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 20971520 ] || [ "$MA" -lt 41943040 ]; then say "STOP resources"; exit 3; fi
listing BEFORE
mkdir -m 700 "$R" "$R/admin" "$R/journal" "$R/launch" || { say "STOP mkdir"; exit 3; }
cp "$R8/launch/p01.tgz" "$R8/launch/t1.tgz" "$R/launch/" || { say "STOP copy archives"; exit 3; }
G1=$(sha256sum "$R/launch/p01.tgz" | awk '{print $1}')
G2=$(sha256sum "$R/launch/t1.tgz" | awk '{print $1}')
say "TGZ $G1 $G2"
if [ "$G1" != "$P01_TGZ" ] || [ "$G2" != "$KIT_TGZ" ]; then say "STOP tgz digest"; exit 3; fi
tar -xzf "$R/launch/p01.tgz" -C "$R" --no-same-owner --no-same-permissions || { say "STOP untar p01"; exit 3; }
tar -xzf "$R/launch/t1.tgz" -C "$R" --no-same-owner --no-same-permissions || { say "STOP untar t1"; exit 3; }
F1=$(sha256sum "$R/code/FILES.json" | awk '{print $1}')
F2=$(sha256sum "$R/t1/FILES.json" | awk '{print $1}')
say "FILES_JSON $F1 $F2"
if [ "$F1" != "$P01" ] || [ "$F2" != "$KIT" ]; then say "STOP package or kit digest"; exit 3; fi
if [ ! -f "$R/code/$ADD" ]; then say "STOP addendum absent"; exit 3; fi
fake() { printf '%s' "NDPNet-T1-REHEARSAL-FAKE-NOT-A-RECEIPT:$1" | sha256sum | awk '{print $1}'; }
END=$(( $(date +%s%N) + 172800000000000 ))
printf '{"absent": [], "attempt": "%s", "cpus": %s, "end_ns": %s, "external": {"clearance": "%s", "fixed_decision_sha256": "%s", "inventory_review_sha256": "%s", "positive_control": "%s", "source": "%s"}, "fake": ["clearance", "closed", "fixed_decision_sha256", "inventory_review_sha256", "positive_control", "release", "restricted", "source"], "kit_sha256": "%s", "mode": "rehearsal", "numeric_inventory_sha256": null, "package_sha256": "%s", "policy_steps": [1, 2, 3], "policy_threads": 8, "projection": {"closed": "%s", "restricted": "%s"}, "release_sha256": "%s", "root": "%s", "timing_steps": 200, "worker_bytes": %s}\n' \
  "$A" "$CS" "$END" "$(fake clearance)" "$(fake fixed_decision_sha256)" "$(fake inventory_review_sha256)" \
  "$(fake positive_control)" "$(fake source)" "$KIT" "$P01" "$(fake closed)" "$(fake restricted)" "$(fake release)" "$R" "$WB" \
  > "$R/launch/session.json"
HS=$(sha256sum "$R/launch/session.json" | awk '{print $1}')
say "SESSION $A $HS"
cat "$R/launch/session.json"
cd "$R" || exit 3
T0=$(date +%s)
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R/t1/t1_run.py" "$R/launch/session.json" "$HS" --dry > "$R/launch/dry.txt" 2> "$R/launch/dry.err" < /dev/null
RC=$?
say "DRY rc=$RC seconds=$(( $(date +%s) - T0 ))"
cat "$R/launch/dry.txt"
tail -c 2000 "$R/launch/dry.err"
say "AFTER_DRY journal=$(ls -A "$R/journal" | wc -l) admin=$(ls -A "$R/admin" | wc -l) restricted=$( [ -e "$R/restricted" ] && echo EXISTS || echo ABSENT ) real_root=$( [ -e "$RF" ] && echo EXISTS || echo ABSENT )"
NL=$(wc -l < "$R/launch/dry.txt")
INV=$(grep -o '"numeric_inventory": "[0-9a-f]*"' "$R/launch/dry.txt" | awk -F'"' '{print $4}')
CPU=$(grep -o '"cpus": \[[0-9, ]*\]' "$R/launch/dry.txt")
OK=$(grep -c '"dry": "ok"' "$R/launch/dry.txt")
say "DRY_FIELDS lines=$NL inventory=$INV $CPU dry_ok_lines=$OK"
if [ "$RC" = 0 ] && [ "$NL" = 1 ] && [ "$OK" = 1 ] && [ "$CPU" = '"cpus": [8, 11, 15, 16, 17, 18, 21, 22]' ] && [ "$INV" = "$EXPECT" ]; then
  say "INVENTORY_MATCH yes $INV"
else
  say "INVENTORY_MATCH no printed=$INV expected=$EXPECT"
fi
listing AFTER
say "DRY10 end"
