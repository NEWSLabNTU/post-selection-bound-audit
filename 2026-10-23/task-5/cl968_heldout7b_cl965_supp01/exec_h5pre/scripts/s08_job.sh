#!/bin/bash
# CL968 supplement 08 item 1 job on 241 (launched detached by r24): a second H5 build from the same scenes/ with the same
# driver, writer, interpreter and launch line as the supplement 07 job (s07_job.sh 88b93ab0, build step lines 81-95),
# output h5_b/ and work work_b/; then byte comparison of the two H5 directories and, if 0.h5 or provenance.jsonl differ,
# the key-by-key field comparison of s07_compare.py (a4c28e8b) with build 1 in the place of the reference H5.
# Not done here (supplement 08 item 1): no pull (scenes/ is read in place, never written), no dev H5 access.
# Every write goes under /home/thsxw/cl968_h5rehearsal: run_b/, h5_b/, work_b/, tmp/. No GPU, no deletion.
# Steps (markers and outputs in $J = run_b/):
#  pre    clock, nvidia-smi, free -g, load, df /home (stop below 100 GB available)
#  x0     snapshots (sha) of /home/thsxw/cl133, of build 1's h5/ and of scenes/
#  c0     sha256 of the CL133 files used in place against s07_cl133_sums.txt; stop on mismatch
#  tpre   P1: sha256 of every file under scenes/ just before the build
#  p2pre  P2-style snapshot of the bound writer file
#  build  run_cl133_b1.py with inputs/plan_s08.json, launched exactly as in s07_job.sh
#  tpost  sha256 of every file under scenes/ just after the build
#  p2     s07_p2check.py on build 2;  p1list  s07_p1check.py on build 2;  p1  s08_p1check.py (both builds)
#  bytes  sha256 and cmp of every file of h5/ and h5_b/
#  cmp    only if 0.h5 or provenance.jsonl differ: s07_compare.py, reference = build 1 (h5/), new = build 2 (h5_b/)
#  x1     the three snapshots again; each must be identical
# Rehearsal-only overrides (unset on 241; listed in run_b/overrides.txt): CL968_T, CL968_B, CL968_PY, CL968_DFP,
# CL968_CL133_SUMS, CL968_A_SHA, CL968_P3_STUB.
set -u
export LC_ALL=C
T=${CL968_T:-/home/thsxw/cl968_h5rehearsal}
B=${CL968_B:-/home/thsxw/cl133}
PY=${CL968_PY:-/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python}
DFP=${CL968_DFP:-/home}
A_SHA=${CL968_A_SHA:-1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19}
WRITER_SHA=651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
CMP_SHA=25cea6d8bf46a54ac9bd4d2983f52eaf7cea82cb91c809a108bfd2e2e74469f8
I=$T/inputs; J=$T/run_b; S=$T/scenes; HA=$T/h5; H=$T/h5_b; W=$T/work_b
SUMS133=${CL968_CL133_SUMS:-$I/s07_cl133_sums.txt}
cd "$J" || exit 9
date '+%F %T %z' > job_start.txt
{ for v in CL968_T CL968_B CL968_PY CL968_DFP CL968_CL133_SUMS CL968_A_SHA CL968_P3_STUB; do
    [ -n "${!v:-}" ] && echo "$v=${!v}"; done; echo "[end overrides]"; } > overrides.txt
stopat() { echo "$1 $(date '+%F %T %z')" > job_stopped_at.txt; date '+%F %T %z' > job_end.txt; exit "${2:-1}"; }
CK=(env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= TMPDIR="$T/tmp" nice -n 19 ionice -c2 -n7 "$PY" -I -B)
mkdir -p "$T/tmp"
scenetable() { ( cd "$S" && find . -type f -print0 | sort -z | xargs -0 sha256sum ) > "$1" 2>&1; }

# ---- pre
{ echo "== clock"; date '+%F %T %z'; echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g; echo "== load"; cat /proc/loadavg; echo "== df $DFP"; df -B1 "$DFP"; } > pre.out 2>&1
AV=$(df -B1 --output=avail "$DFP" | tail -1 | tr -d ' ')
echo "available $AV margin 100000000000" >> pre.out
{ [ -n "$AV" ] && [ "$AV" -ge 100000000000 ]; } || stopat "pre: below margin" 4

# ---- x0
: > x0.out
for p in "cl133 $B" "h5a $HA" "scenes $S"; do set -- $p
  "${CK[@]}" "$I/s06_treesnap.py" "$2" "$J/snap_$1_pre.txt" --sha >> x0.out 2>&1 || stopat "x0: treesnap $1" 5; done

# ---- c0
( cd "$B" && sha256sum -c "$SUMS133" ) > c0.out 2>&1; RC=$?
echo "c0 rc $RC" >> c0.out; [ $RC -eq 0 ] || stopat "c0: CL133 file digest mismatch" 5

# ---- tpre
scenetable "$J/scenes_b_pre.txt"
echo "scene table before build 2: $(wc -l < "$J/scenes_b_pre.txt") lines" > tpre.out

# ---- p2pre
"${CK[@]}" "$I/s07_p2check.py" snap "$B/code/base_dataset_provenance_cl133.py" "$J/p2_pre.json" > p2pre.out 2>&1 || stopat "p2pre" 7

# ---- build (as in s07_job.sh: deploy/stage_b_build.sh launch line, paths of build 2)
date '+%F %T %z' > build_start.txt
[ -e "$W" ] && stopat "build: $W exists" 8
[ -e "$H" ] && stopat "build: $H exists" 8
mkdir -p "$W" && cd "$W" || stopat "build: work dir" 8
PLAN_SHA=$(sha256sum "$I/plan_s08.json" | cut -c1-64)
/usr/bin/time -v env -i HOME=$HOME PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  MPLCONFIGDIR=$W/mpl XDG_CACHE_HOME=$W/cache TMPDIR=$W/tmp NUMBA_CACHE_DIR=$W/numba \
  nice -n 19 $PY -I -B $B/code/run_cl133_b1.py "$I/plan_s08.json" "$PLAN_SHA" > "$J/build.out" 2> "$J/build.err"
BRC=$?
cd "$J"
date '+%F %T %z' > build_end.txt
echo "build rc $BRC" > build.rc

# ---- tpost (taken whatever the build rc, so a failed build 2 is still diagnosable)
scenetable "$J/scenes_b_post.txt"
echo "scene table after build 2: $(wc -l < "$J/scenes_b_post.txt") lines" > tpost.out
[ $BRC -eq 0 ] || stopat "build: rc $BRC" 8

# ---- p2, p1list, p1
"${CK[@]}" "$I/s07_p2check.py" snap "$B/code/base_dataset_provenance_cl133.py" "$J/p2_post.json" > p2post.out 2>&1
"${CK[@]}" "$I/s07_p2check.py" check "$H/build_receipt.json" "$J/p2_pre.json" "$J/p2_post.json" "$WRITER_SHA" "$I/plan_s08.json" > p2.out 2>&1
"${CK[@]}" "$I/s07_p1check.py" "$I/s07_rows.json" "$H/0.h5" "$H/provenance.jsonl" "$S" > p1list.out 2>&1
"${CK[@]}" "$I/s08_p1check.py" "$I/s07_pull_sums.txt" "$T/run/pullsum.out" "$J/scenes_b_pre.txt" "$J/scenes_b_post.txt" \
  "$HA/build_receipt.json" "$H/build_receipt.json" "$I/plan_s07.json" "$I/plan_s08.json" "$WRITER_SHA" > p1.out 2>&1

# ---- bytes
date '+%F %T %z' > bytes_start.txt
{ echo "files in h5/: $(ls "$HA" | tr '\n' ' ')"; echo "files in h5_b/: $(ls "$H" | tr '\n' ' ')"
  for f in $( (ls "$HA"; ls "$H") | sort -u); do
    a=$(sha256sum "$HA/$f" 2>/dev/null | cut -c1-64); b=$(sha256sum "$H/$f" 2>/dev/null | cut -c1-64)
    if [ -z "$a" ] || [ -z "$b" ]; then v="ONLY IN ONE"; elif cmp -s "$HA/$f" "$H/$f"; then v=SAME; else v=DIFFERENT; fi
    echo "BYTES $f: $v; size $(stat -c %s "$HA/$f" 2>/dev/null) / $(stat -c %s "$H/$f" 2>/dev/null); sha ${a:-none} / ${b:-none}"
  done; } > bytes.out 2>&1
H5V=$(awk '$2=="0.h5:"{print $3}' bytes.out | tr -d ';'); PV=$(awk '$2=="provenance.jsonl:"{print $3}' bytes.out | tr -d ';')
echo "0.h5 $H5V; provenance.jsonl $PV" >> bytes.out

# ---- cmp
date '+%F %T %z' > cmp_start.txt
if [ "$H5V" = SAME ] && [ "$PV" = SAME ]; then
  echo "cmp skipped: 0.h5 and provenance.jsonl byte-identical" > cmp.out; echo "compare rc skipped" > cmp.rc
else
  STUB=(); [ -n "${CL968_P3_STUB:-}" ] && STUB=(--p3-stub-always-same)
  "${CK[@]}" "$I/s07_compare.py" --rows "$I/s07_rows.json" --new-h5 "$H/0.h5" --new-prov "$H/provenance.jsonl" \
    --dev-h5 "$HA/0.h5" --dev-h5-sha "$A_SHA" --dev-prov "$HA/provenance.jsonl" \
    --cmp-module "$B/code/cl133_compare.py" --cmp-module-sha "$CMP_SHA" --out-json "$J/compare.json" "${STUB[@]}" > cmp.out 2>&1
  echo "compare rc $?" > cmp.rc
fi
date '+%F %T %z' > cmp_end.txt

# ---- x1
: > x1.out
for p in "cl133 $B X1-CL133" "h5a $HA X1-H5A" "scenes $S X1-SCENES"; do set -- $p
  "${CK[@]}" "$I/s06_treesnap.py" "$2" "$J/snap_$1_post.txt" --sha >> x1.out 2>&1
  "${CK[@]}" "$I/s06_treecmp.py" same "$3" "$J/snap_$1_pre.txt" "$J/snap_$1_post.txt" >> x1.out 2>&1; done
{ echo "== after"; date '+%F %T %z'; df -B1 "$DFP"; du -sb "$H" "$W" "$J"; } > post.out 2>&1
date '+%F %T %z' > job_end.txt
echo "JOB_DONE" >> job_end.txt
