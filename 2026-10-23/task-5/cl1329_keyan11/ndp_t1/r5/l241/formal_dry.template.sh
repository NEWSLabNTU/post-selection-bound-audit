# Formal root and the one formal dry run of the NDPNet T1 first read, attempt NDPNet-CL1330-T1-a01 (research 11,
# 2026-12-24; owner approval and coordinator start conditions ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md item 6,
# first half: one formal --dry whose numeric inventory digest must be aad37f41... and whose other fields equal the
# release RELEASE_NDP_T1_FINAL03_20261224.md; then a read-only listing of the cores every MTR process may use).
# Builds the formal root (admin, journal, launch 0700; code and t1 unpacked from r08's archives, digests checked),
# writes launch/RELEASE.md, launch/S5_PROJECTION.json and launch/session.json from the embedded bytes (digests checked),
# runs t1_run.py --dry once under the production interpreter: it writes nothing in the journal or admin and spends
# nothing.  Does not start the run.  Deletes nothing, signals nothing.  Reads no label, no truth.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
P01=4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
KIT=ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6
P01_TGZ=b35037e94d2237af583270f725ebd439b8bf3bc2994a4b4b3a96ca06abb68e10
KIT_TGZ=ae411dcf1cb14fd26d13a003be674733e6b5f04f33efb26c3205e3c36b3d4294
EXPECT=aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880
ENVR10=db202a53ed4dac5bba7f47b8774d4da8c9971d876a23e2dabb45a953f2b3edb9
REL=__REL_SHA__
PRJ=__PRJ_SHA__
HS=__SES_SHA__
A=NDPNet-CL1330-T1-a01
R=/home/thsxw/cl1330_ndp_t1_$A
R8=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r08
ADD=tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
CORES='8 11 15 16 17 18 21 22'
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
say() { echo "$(date '+%F %T') $*"; }
cpulist() { echo "$1" | tr ',' '\n' | awk -F- 'NF==2{for(i=$1;i<=$2;i++)print i} NF==1&&$1!=""{print $1}'; }
mtrcheck() {   # $1 tag: every MTR process (command line names mtr, receive241 or cl1341) and its allowed cores against the 8
  local p c al ov n=0 bad=0
  for p in $(pgrep -f -i 'mtr|receive241|cl1341'); do
    [ "$p" = "$$" ] && continue
    c=$(cat /proc/$p/comm 2>/dev/null) || continue
    case "$c" in tmux*|bash|sh|sleep|tee|ssh|sshd|"") continue;; esac
    al=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status 2>/dev/null)
    ov=$(cpulist "$al" | awk -v c=" $CORES " 'index(c, " "$1" ") {n++} END {print n+0}')
    n=$((n+1)); [ "$ov" -gt 0 ] && bad=$((bad+1))
    say "$1 MTRPROC pid=$p user=$(stat -c %U /proc/$p 2>/dev/null) comm=$c allowed=$al overlap=$ov args=$(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-120)"
  done
  say "$1 MTR_CHECK processes=$n overlapping=$bad"
  say "$1 LOAD $(cut -d' ' -f1-3 /proc/loadavg)"
  ps -eo pid,user,psr,ni,pcpu,comm --no-headers | awk -v t="$1" -v c=" $CORES " 'index(c, " "$3" ") && $5 > 1.0 { print t, "ON8", $0 }'
}
say "FDRY start $A"
if [ -e "$R" ]; then say "STOP formal root exists"; exit 3; fi
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
say "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 20971520 ] || [ "$MA" -lt 41943040 ]; then say "STOP resources"; exit 3; fi
mtrcheck BEFORE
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
base64 -d > "$R/launch/RELEASE.md" <<'B64_RELEASE'
__B64_REL__
B64_RELEASE
base64 -d > "$R/launch/S5_PROJECTION.json" <<'B64_PROJECTION'
__B64_PRJ__
B64_PROJECTION
base64 -d > "$R/launch/session.json" <<'B64_SESSION'
__B64_SES__
B64_SESSION
X1=$(sha256sum "$R/launch/RELEASE.md" | awk '{print $1}')
X2=$(sha256sum "$R/launch/S5_PROJECTION.json" | awk '{print $1}')
X3=$(sha256sum "$R/launch/session.json" | awk '{print $1}')
say "PLACED release=$X1 projection=$X2 session=$X3"
if [ "$X1" != "$REL" ] || [ "$X2" != "$PRJ" ] || [ "$X3" != "$HS" ]; then say "STOP placed digest"; exit 3; fi
cat "$R/launch/session.json"
cd "$R" || exit 3
T0=$(date +%s)
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R/t1/t1_run.py" "$R/launch/session.json" "$HS" --dry > "$R/launch/dry_formal.txt" 2> "$R/launch/dry_formal.err" < /dev/null
RC=$?
say "DRY rc=$RC seconds=$(( $(date +%s) - T0 ))"
cat "$R/launch/dry_formal.txt"
tail -c 3000 "$R/launch/dry_formal.err"
NJ=$(ls -A "$R/journal" | wc -l); NA=$(ls -A "$R/admin" | wc -l)
RS=$( [ -e "$R/restricted" ] && echo EXISTS || echo ABSENT )
say "AFTER_DRY journal=$NJ admin=$NA restricted=$RS"
D="$R/launch/dry_formal.txt"
NL=$(wc -l < "$D")
miss=""
for want in '"dry": "ok"' "\"attempt\": \"$A\"" '"mode": "formal"' '"cpus": [8, 11, 15, 16, 17, 18, 21, 22]' \
            "\"numeric_inventory\": \"$EXPECT\"" '"compiled": true' '"training_files": 9' '"bound_inputs": 10' \
            '"absent": []' '"outside_opened": null'; do
  [ "$(grep -cF "$want" "$D")" = 1 ] || miss="$miss|$want"
done
ER=$(grep -o '"environment_record": "[0-9a-f]*"' "$D" | awk -F'"' '{print $4}')
say "ENV_RECORD $ER same_as_r10=$( [ "$ER" = "$ENVR10" ] && echo yes || echo no )"
if [ "$RC" = 0 ] && [ "$NL" = 1 ] && [ -z "$miss" ] && [ "$NJ" = 0 ] && [ "$NA" = 0 ] && [ "$RS" = ABSENT ]; then
  say "FORMAL_DRY_MATCH yes"
else
  say "FORMAL_DRY_MATCH no rc=$RC lines=$NL missing=[$miss]"
fi
mtrcheck AFTER
say "FDRY end"
