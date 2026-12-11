set -eu
p=3192178
t=/mnt/evo/thsxw/cl436_a_dev35_02
if test -f "$t/source_stage.exit"; then
    printf 'stage_exit='
    cat -- "$t/source_stage.exit"
    tail -n 12 -- "$t/source_stage.out"
else
    ps -o pid,ppid,stat,etime,%cpu,rss,comm --pid "$p" --ppid "$p" || test -f "$t/source_stage.exit"
    stat --printf='capture_bytes=%s\n' "$t/source_stage.out"
fi
for f in "$t/stage/extract.out" "$t/stage/extract_verify.out" "$t/stage/STAGE_RECEIPT.json"; do
    if test -f "$f"; then stat --printf='%n bytes=%s\n' "$f"; fi
done
