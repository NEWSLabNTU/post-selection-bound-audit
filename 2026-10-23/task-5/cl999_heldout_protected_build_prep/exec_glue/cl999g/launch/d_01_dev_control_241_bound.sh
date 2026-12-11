set -u
umask 077
# CL999G d_01 (DRAFT for supplement 02, not run in supplement 01): dev positive control.  The four @@ values are bound by
# supplement 02 (purpose, registration file and digest for check_split, dev cache directory); the script stops while
# any is unbound.  The cl149 dev access-log entry is written on the PC before this runs.  The dev H5 path is not an
# argument: the reader uses its bound path.  Counts only; strace records every open, and two counts are printed:
# opens of the bound dev H5 and opens of any path naming the held-out build root.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
PURPOSE='ho7b_reader_dev_control'
REG='/home/thsxw/cl999_ho7b_decision/inputs/OWNER_MESSAGE_2026-12-08_1803.txt'
REGSHA='dffb3fe8560b894dd9c6ccd89d581bae7a0475cbe0f020da2c8d6fd0e8afac8c'
CACHE='/home/thsxw/cl131/formal_s20261007/cache_v2'
for v in "$PURPOSE" "$REG" "$REGSHA" "$CACHE"; do case "$v" in @@*) echo "unbound value, stop"; exit 4;; esac; done
W=/home/thsxw/cl999_ho7b_decision
J=/home/thsxw/cl999_glue_rehearsal/join_build
O="$J/dev_control_01"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test ! -e "$O" || { echo "output dir exists, stop"; exit 4; }
test "$(sha256sum -- "$J/code_g1/dev_control_compare.py" | cut -d" " -f1)" = 35181dbf26530f18a2ccdbe28b9671414b6cd3368e4d47f62c6054c3c31b47fc || { echo "dev_control_compare.py MISMATCH"; exit 4; }
test "$(sha256sum -- "$J/code_g1/ho7b_join_reader.py" | cut -d" " -f1)" = e0839712c4903cbac6d68dc09974bba038a839ebfdcc3b022b518279926f99b5 || { echo "ho7b_join_reader.py MISMATCH"; exit 4; }
test "$(sha256sum -- "$REG" | cut -d" " -f1)" = "$REGSHA" || { echo "registration digest MISMATCH"; exit 4; }
mkdir -m 0700 "$O"
echo "start (241 clock): $(date '+%F %T %z')"
strace -f -qq -yy -e trace=open,openat,openat2 -o "$O/dev_control.trace" nice -n 19 "$PY" -I -B "$J/code_g1/dev_control_compare.py" "$W/code_r3" "$CACHE" "$PURPOSE" "$REG" "$REGSHA" "$O" </dev/null > "$O/dev_control.out" 2>&1
echo "dev control rc $?"
echo "end (241 clock): $(date '+%F %T %z')"
cat "$O/dev_control.out"
echo "opens naming the bound dev H5: $(grep -c '"/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5"' "$O/dev_control.trace")"
echo "opens naming the held-out build root: $(grep -c 'cl999_heldout_build' "$O/dev_control.trace")"
sha256sum -- "$O/dev_control.out" "$O/dev_control_counts.json" "$O/dev_control.trace"
