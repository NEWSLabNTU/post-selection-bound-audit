nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader || exit $?
set -eu
run=/home/thsxw/cl436_womd_reader/cl871_b/attempt_01
date -Ins
if test -L "$run"; then
    printf 'B_RECONNECT attempt_01=symlink\n'
elif test -d "$run"; then
    printf 'B_RECONNECT attempt_01=present\n'
    for name in launch.pid controller.exit 20261006.exit 20261007.exit 20261008.exit; do
        if test -f "$run/$name" && test ! -L "$run/$name"; then
            printf '%s=' "$name"
            cat "$run/$name"
        fi
    done
elif test -e "$run"; then
    printf 'B_RECONNECT attempt_01=unexpected_type\n'
else
    printf 'B_RECONNECT attempt_01=absent\n'
fi
