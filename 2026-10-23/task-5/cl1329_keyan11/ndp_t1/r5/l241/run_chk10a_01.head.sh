# Step 10a label-free walk on 241 (research 11, 2026-12-24; coordinator acceptance ORDER_TONGCHOU_ACCEPT_DRY_10A_20261224.md
# item 2).  In the rehearsal root r10 after its dry run: writes chk10a_01.py (embedded below, digest checked) into the
# root's launch folder and runs it once under the production interpreter on the release's 8 cores, nice 19, idle I/O.
# The locator file is stat-ed once here (size and modification time) and is never opened; no scene is opened.  The
# DenseTNT T1 provider file is hashed once.  Writes only in the r10 root.  Deletes nothing, signals nothing.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
A=NDPNet-T1-REHEARSAL-r10
R=/home/thsxw/cl1330_ndp_t1_$A
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
LOC=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json
DP=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/code/provider24.py
CHK=9500304855db007f4a517346cec06437e8aa8dda6f20b3a4e62fcff7093497da
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
say() { echo "$(date '+%F %T') $*"; }
say "CHK10A start"
if [ -e "$RF" ]; then say "STOP real root exists"; exit 3; fi
if [ ! -d "$R" ] || ! grep -qF '"dry": "ok"' "$R/launch/dry.txt"; then say "STOP r10 dry not ok"; exit 3; fi
if [ -e "$R/launch/chk10a_01.py" ]; then say "STOP check file exists"; exit 3; fi
cat > "$R/launch/chk10a_01.py" <<'EOF_CHK10A_01'
