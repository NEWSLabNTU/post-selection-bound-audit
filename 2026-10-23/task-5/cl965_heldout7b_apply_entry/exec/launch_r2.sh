set -eu
umask 077
root=/home/thsxw/cl131/cl965_apply_entry/stage1_r2
test -f "$root/R3_COMPLETE_UTC"
test ! -e "$root/R2_START_UTC"
command -v strace >/dev/null
date -u '+%Y-%m-%dT%H:%M:%SZ' > "$root/R2_START_UTC"
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
export TMPDIR="$root/private" HOME="$root/private" CUDA_VISIBLE_DEVICES=''
nohup setsid nice -n 19 ionice -c2 -n7 bash -c '
    root="$1"
    cd "$root"
    ulimit -c 0
    py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
    strace -f -qq -yy -e trace=open,openat,openat2 -o "$root/private/read.trace" \
        "$py" -I -B "$root/code/apply_dev.py" "$root/input" "$root/private" </dev/null >/dev/null 2>&1
    rc=$?
    date -u "+%Y-%m-%dT%H:%M:%SZ" > "$root/R2_END_UTC"
    printf "%s\n" "$rc" > "$root/R2_RC"
    if test "$rc" -eq 0; then printf "1\n" > "$root/R2_PASS"; else printf "0\n" > "$root/R2_PASS"; fi
' _ "$root" </dev/null >/dev/null 2>&1 &
