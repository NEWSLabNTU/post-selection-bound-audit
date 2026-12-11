#!/bin/bash
# CL968 supplement 07 job on 241 (launched detached by r20). Every write goes under /home/thsxw/cl968_h5rehearsal
# (section 3 item 2); 243 is read only inside cl968_rehearsal/ (item 3); no GPU (CUDA_VISIBLE_DEVICES empty); no sudo.
# Steps (markers and outputs in $J = run/):
#  pre   clock, nvidia-smi, free -g, load, df /home (stop below 100 GB available)
#  x0    snapshot of /home/thsxw/cl133 (read in place: driver, writer, E package, sources) and stat of the dev H5 dir
#  c0    sha256 of the CL133 files the run uses in place, against s07_cl133_sums.txt; stop on mismatch
#  pull  item 2: rsync from 243 (243 side nice -n 19 ionice -c2 -n7, REPORT_CL133 line 199) of out_h0_a/scenarios/,
#        dataset_summary.pkl, dataset_mapping.pkl into scenes/; sha256sum -c against the 243 source sums; 57 files
#  p2pre P2: snapshot (sha, inode, size, mtime) of the bound writer file before the build
#  build item 3: the CL133 driver run_cl133_b1.py (00180434) unchanged, launched as deploy/stage_b_build.sh (c8e00e61)
#        launches it (env -i, thread counts 1, caches under work/, python -I -B, cwd work/, nice -n 19, /usr/bin/time -v);
#        plan = inputs/plan_s07.json (output h5/, work work/, 55 scenes); the driver's strict guard aborts on any write
#        outside h5/ and work/
#  p2    P2 check;  p1  P1 check;  cmp  item 4 comparison with the P3 control (s07_compare.py)
#  x1    snapshot of /home/thsxw/cl133 again (must be identical) and stat of the dev H5 dir again (must be identical)
# Rehearsal-only overrides (unset on 241; listed in run/overrides.txt): CL968_T, CL968_B, CL968_PY, CL968_DH,
# CL968_SRC (local source dir instead of 243), CL968_DFP, CL968_CL133_SUMS, CL968_P3_STUB, CL968_DEV_SHA.
set -u
export LC_ALL=C
T=${CL968_T:-/home/thsxw/cl968_h5rehearsal}
B=${CL968_B:-/home/thsxw/cl133}
PY=${CL968_PY:-/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python}
DH=${CL968_DH:-/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1}
DFP=${CL968_DFP:-/home}
SRC243=/mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal/out_h0_a
DEV_SHA=${CL968_DEV_SHA:-ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa}
WRITER_SHA=651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
CMP_SHA=25cea6d8bf46a54ac9bd4d2983f52eaf7cea82cb91c809a108bfd2e2e74469f8
I=$T/inputs; J=$T/run; S=$T/scenes; H=$T/h5; W=$T/work
SUMS133=${CL968_CL133_SUMS:-$I/s07_cl133_sums.txt}
cd "$J" || exit 9
date '+%F %T %z' > job_start.txt
{ for v in CL968_T CL968_B CL968_PY CL968_DH CL968_SRC CL968_DFP CL968_CL133_SUMS CL968_P3_STUB CL968_DEV_SHA; do
    [ -n "${!v:-}" ] && echo "$v=${!v}"; done; echo "[end overrides]"; } > overrides.txt
stopat() { echo "$1 $(date '+%F %T %z')" > job_stopped_at.txt; date '+%F %T %z' > job_end.txt; exit "${2:-1}"; }
CK=(env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= TMPDIR="$T/tmp" nice -n 19 ionice -c2 -n7 "$PY" -I -B)
mkdir -p "$T/tmp"

# ---- pre
{ echo "== clock"; date '+%F %T %z'; echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g; echo "== load"; cat /proc/loadavg; echo "== df $DFP"; df -B1 "$DFP"; } > pre.out 2>&1
AV=$(df -B1 --output=avail "$DFP" | tail -1 | tr -d ' ')
echo "available $AV margin 100000000000" >> pre.out
{ [ -n "$AV" ] && [ "$AV" -ge 100000000000 ]; } || stopat "pre: below margin" 4

# ---- x0
"${CK[@]}" "$I/s06_treesnap.py" "$B" "$J/snap_cl133_pre.txt" --sha > x0.out 2>&1 || stopat "x0: treesnap rc $?" 5
ls -l --time-style=full-iso -i "$DH" > devdir_pre.txt 2>&1 || stopat "x0: dev dir stat" 5

# ---- c0
( cd "$B" && sha256sum -c "$SUMS133" ) > c0.out 2>&1; RC=$?
echo "c0 rc $RC" >> c0.out; [ $RC -eq 0 ] || stopat "c0: CL133 file digest mismatch" 5

# ---- pull
date '+%F %T %z' > pull_start.txt
mkdir "$S" || stopat "pull: mkdir scenes" 6
if [ -n "${CL968_SRC:-}" ]; then
  rsync -a --stats "$CL968_SRC/scenarios" "$S/" > pull.out 2>&1; R1=$?
  rsync -a --stats "$CL968_SRC/dataset_summary.pkl" "$CL968_SRC/dataset_mapping.pkl" "$S/" >> pull.out 2>&1; R2=$?
else
  SSHCMD="ssh -i $HOME/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10"
  RP="nice -n 19 ionice -c2 -n7 rsync"
  nice -n 19 rsync -a --stats --rsync-path="$RP" -e "$SSHCMD" "thsxw@10.4.42.243:$SRC243/scenarios" "$S/" > pull.out 2>&1 < /dev/null; R1=$?
  nice -n 19 rsync -a --stats --rsync-path="$RP" -e "$SSHCMD" "thsxw@10.4.42.243:$SRC243/dataset_summary.pkl" "$S/" >> pull.out 2>&1 < /dev/null; R2=$?
  nice -n 19 rsync -a --stats --rsync-path="$RP" -e "$SSHCMD" "thsxw@10.4.42.243:$SRC243/dataset_mapping.pkl" "$S/" >> pull.out 2>&1 < /dev/null; R3=$?
  R2=$((R2 + R3))
fi
date '+%F %T %z' > pull_end.txt
echo "rsync rc $R1 $R2" >> pull.out; [ $R1 -eq 0 ] && [ $R2 -eq 0 ] || stopat "pull: rsync" 6
( cd "$S" && sha256sum -c "$I/s07_pull_sums.txt" ) > pullsum.out 2>&1; RC=$?
NF=$(find "$S" -type f | wc -l)
NX=$(wc -l < "$I/s07_pull_sums.txt")
echo "sha256sum -c rc $RC; OK lines $(grep -c ': OK$' pullsum.out); files under scenes $NF (expected = lines of the sums file: $NX)" >> pullsum.out
{ [ $RC -eq 0 ] && [ "$NF" -eq "$NX" ]; } || stopat "pull: digest or count mismatch" 6

# ---- p2pre
"${CK[@]}" "$I/s07_p2check.py" snap "$B/code/base_dataset_provenance_cl133.py" "$J/p2_pre.json" > p2pre.out 2>&1 || stopat "p2pre" 7

# ---- build (as deploy/stage_b_build.sh, paths of this rehearsal)
date '+%F %T %z' > build_start.txt
[ -e "$W" ] && stopat "build: $W exists" 8
[ -e "$H" ] && stopat "build: $H exists" 8
mkdir -p "$W" && cd "$W" || stopat "build: work dir" 8
PLAN_SHA=$(sha256sum "$I/plan_s07.json" | cut -c1-64)
/usr/bin/time -v env -i HOME=$HOME PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  MPLCONFIGDIR=$W/mpl XDG_CACHE_HOME=$W/cache TMPDIR=$W/tmp NUMBA_CACHE_DIR=$W/numba \
  nice -n 19 $PY -I -B $B/code/run_cl133_b1.py "$I/plan_s07.json" "$PLAN_SHA" > "$J/build.out" 2> "$J/build.err"
BRC=$?
cd "$J"
date '+%F %T %z' > build_end.txt
echo "build rc $BRC" > build.rc
[ $BRC -eq 0 ] || stopat "build: rc $BRC" 8

# ---- p2, p1
"${CK[@]}" "$I/s07_p2check.py" snap "$B/code/base_dataset_provenance_cl133.py" "$J/p2_post.json" > p2post.out 2>&1
"${CK[@]}" "$I/s07_p2check.py" check "$H/build_receipt.json" "$J/p2_pre.json" "$J/p2_post.json" "$WRITER_SHA" "$I/plan_s07.json" > p2.out 2>&1
"${CK[@]}" "$I/s07_p1check.py" "$I/s07_rows.json" "$H/0.h5" "$H/provenance.jsonl" "$S" > p1.out 2>&1

# ---- cmp
date '+%F %T %z' > cmp_start.txt
STUB=(); [ -n "${CL968_P3_STUB:-}" ] && STUB=(--p3-stub-always-same)
"${CK[@]}" "$I/s07_compare.py" --rows "$I/s07_rows.json" --new-h5 "$H/0.h5" --new-prov "$H/provenance.jsonl" \
  --dev-h5 "$DH/0.h5" --dev-h5-sha "$DEV_SHA" --dev-prov "$DH/provenance.jsonl" \
  --cmp-module "$B/code/cl133_compare.py" --cmp-module-sha "$CMP_SHA" --out-json "$J/compare.json" "${STUB[@]}" > cmp.out 2>&1
echo "compare rc $?" > cmp.rc
date '+%F %T %z' > cmp_end.txt

# ---- x1
"${CK[@]}" "$I/s06_treesnap.py" "$B" "$J/snap_cl133_post.txt" --sha > x1.out 2>&1
"${CK[@]}" "$I/s06_treecmp.py" same X1-CL133 "$J/snap_cl133_pre.txt" "$J/snap_cl133_post.txt" >> x1.out 2>&1
ls -l --time-style=full-iso -i "$DH" > devdir_post.txt 2>&1
if cmp -s devdir_pre.txt devdir_post.txt; then echo "X2-DEVDIR VERDICT: PASS (stat listing identical)"; else echo "X2-DEVDIR VERDICT: FAIL"; fi >> x1.out
{ echo "== after"; date '+%F %T %z'; df -B1 "$DFP"; du -sb "$S" "$H" "$W" "$T"; } > post.out 2>&1
date '+%F %T %z' > job_end.txt
echo "JOB_DONE" >> job_end.txt
