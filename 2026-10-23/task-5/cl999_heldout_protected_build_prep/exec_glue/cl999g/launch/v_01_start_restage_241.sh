set -eu
umask 077
# CL999G v_01 (DRAFT for supplement 02, not run in supplement 01): start the v0/L recomputation, attempt v0L_a1, as a1
# was started (CL999F f_01): CPU only, background, strace of open calls into the private root, nothing printed by python.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
W=/home/thsxw/cl999_ho7b_decision
J=/home/thsxw/cl999_glue_rehearsal/join_build
test ! -e "$W/code_g1"
test ! -e "$W/private_ho7b_v0L_a1"
test ! -e "$W/run_v0L_a1.exit"
command -v strace >/dev/null
test "$(sha256sum -- "$W/code_r3/apply_heldout_r3.py" | cut -d" " -f1)" = 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
test "$(sha256sum -- "$W/inputs/config_ho7b_real.json" | cut -d" " -f1)" = 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6
test "$(sha256sum -- "$W/private_ho7b_a1/seal_manifest.json" | cut -d" " -f1)" = 5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf
mkdir -m 0700 "$W/code_g1"
cp -- "$J/code_g1/restage_v0L.py" "$W/code_g1/restage_v0L.py"
chmod 0400 "$W/code_g1/restage_v0L.py"
test "$(sha256sum -- "$W/code_g1/restage_v0L.py" | cut -d" " -f1)" = be26f604e17482c304ce66d26bdad451fd5258665fd5a95e64cade555e4529ac
mkdir -m 0700 "$W/private_ho7b_v0L_a1"
mkdir -m 0700 "$W/private_ho7b_v0L_a1/runtime"
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
export TMPDIR="$W/private_ho7b_v0L_a1/runtime" HOME="$W/private_ho7b_v0L_a1/runtime" CUDA_VISIBLE_DEVICES=""
echo "start (241 clock): $(date '+%F %T %z')"
nohup setsid nice -n 19 ionice -c2 -n7 bash -c '
    p="$1"; e="$2"; w="$3"; ulimit -c 0
    strace -f -qq -yy -e trace=open,openat,openat2 -o "$p/read.trace" \
        /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B "$w/code_g1/restage_v0L.py" "$w/code_r3" "$w/inputs/config_ho7b_real.json" 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6 "$w/private_ho7b_a1" "$p" </dev/null >/dev/null 2>&1
    rc=$?
    printf "%s\n" "$rc" > "$e"
' _ "$W/private_ho7b_v0L_a1" "$W/run_v0L_a1.exit" "$W" </dev/null >/dev/null 2>&1 &
echo "wrapper pid $!"
sleep 3
pgrep -f "restage_v0L.py" -a | head -4 || true
ls -la "$W/private_ho7b_v0L_a1" | awk 'NR>1{print $1, $5, $9}'
