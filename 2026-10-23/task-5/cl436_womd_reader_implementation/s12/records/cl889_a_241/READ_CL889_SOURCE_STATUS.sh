set -eu
p=3048511
t=/mnt/evo/thsxw/cl436_a_dev35
if test -f "$t/source_stage.exit"; then
    printf 'stage_exit='
    cat -- "$t/source_stage.exit"
    tail -n 12 -- "$t/source_stage.out"
else
    ps -o pid,ppid,stat,etime,%cpu,rss,args --pid "$p" --ppid "$p"
    stat --printf='capture_bytes=%s\n' "$t/source_stage.out"
    if test -f "$t/stage/STAGE_RECEIPT.json"; then
        sha256sum -- "$t/stage/STAGE_RECEIPT.json"
    fi
fi
