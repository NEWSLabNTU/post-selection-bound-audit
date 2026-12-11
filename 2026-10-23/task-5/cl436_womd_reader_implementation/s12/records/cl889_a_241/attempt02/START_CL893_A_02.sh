set -eu
T=/mnt/evo/thsxw/cl436_a_dev35_02
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
L="$T/tools/exec/launch_a_cl893.py"
B="$T/bindings/launch.json"
R="$T/release_r2/RELEASE_RECEIPT.json"
pin=3ae85c0b1e85de4be9683be3ad6ee3d11cc0ff09520d26a82338b50afcd6aded
printf '%s  %s\n' \
    "$pin" "$B" \
    c79faf79a16c0623a428af9dfc2f1ef724fc06c2d48bc6ed7ae71e93757e1563 "$L" \
    798a75f068e1bccaa8ff5e3ebc683741a3854e9dce8add9425cc35817a2ab447 "$R" | sha256sum -c -
for target in run audit ADMISSION.jsonl CL893_A.out CL893_A.exit CL893_A.pid; do
    if test -e "$T/$target" || test -L "$T/$target"; then
        printf 'existing rehearsal attempt marker\n'
        exit 1
    fi
done
set -C
setsid nohup nice -n 19 ionice -c3 bash -c '
    set -C
    export CUDA_VISIBLE_DEVICES="" PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
    "$1" -I -B "$2" "$3" "$4"
    status=$?
    printf "%s\n" "$status" > "$5/CL893_A.exit"
    exit "$status"
' _ "$PY" "$L" "$B" "$pin" "$T" </dev/null >"$T/CL893_A.out" 2>&1 &
pid=$!
printf '%s\n' "$pid" > "$T/CL893_A.pid"
printf 'rehearsal_a_supervisor=%s\n' "$pid"
