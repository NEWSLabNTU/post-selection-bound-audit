set -eu
umask 077
# CL999F f_01 start attempt a1: apply_heldout_r3.py on the real configuration, CPU only, background
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
test ! -e "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1"
test ! -e "/home/thsxw/cl999_ho7b_decision/run_a1.exit"
command -v strace >/dev/null
test "$(sha256sum -- /home/thsxw/cl999_ho7b_decision/code_r3/apply_heldout_r3.py | cut -d" " -f1)" = 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
test "$(sha256sum -- /home/thsxw/cl999_ho7b_decision/inputs/config_ho7b_real.json | cut -d" " -f1)" = 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6
mkdir -m 0700 "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1"
mkdir -m 0700 "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/runtime"
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
export TMPDIR="/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/runtime" HOME="/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/runtime" CUDA_VISIBLE_DEVICES=""
echo "start (241 clock): $(date '+%F %T %z')"
nohup setsid nice -n 19 ionice -c2 -n7 bash -c '
    p="$1"; e="$2"; ulimit -c 0
    strace -f -qq -yy -e trace=open,openat,openat2 -o "$p/read.trace" \
        /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/cl999_ho7b_decision/code_r3/apply_heldout_r3.py /home/thsxw/cl999_ho7b_decision/inputs/config_ho7b_real.json 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6 "$p" </dev/null >/dev/null 2>&1
    rc=$?
    printf "%s\n" "$rc" > "$e"
' _ "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1" "/home/thsxw/cl999_ho7b_decision/run_a1.exit" </dev/null >/dev/null 2>&1 &
echo "wrapper pid $!"
sleep 3
pgrep -f "apply_heldout_r3.py" -a | head -4 || true
ls -la "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1" | awk 'NR>1{print $1, $5, $9}'
