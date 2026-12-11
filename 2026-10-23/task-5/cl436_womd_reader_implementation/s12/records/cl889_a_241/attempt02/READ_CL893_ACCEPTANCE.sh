set -eu
p=3642685
t=/mnt/evo/thsxw/cl436_a_dev35_02/prelaunch_acceptance
if test -f "$t/runner.exit"; then
    printf 'acceptance_exit='
    cat -- "$t/runner.exit"
    test ! -f "$t/runner.out" || tail -n 5 -- "$t/runner.out"
    if test -f "$t/ACCEPTANCE_RECEIPT.json"; then
        sha256sum -- "$t/ACCEPTANCE_RECEIPT.json"
    else
        for f in "$t/cases.err" "$t/compare.err"; do
            if test -s "$f"; then
                sha256sum -- "$f"
                tail -n 2 -- "$f" | sed -n '/^[A-Za-z_][A-Za-z_0-9]*Error: [A-Za-z0-9_ -]*$/p'
            fi
        done
    fi
else
    ps -o pid,ppid,stat,etime,%cpu,rss,comm --pid "$p" --ppid "$p" || test -f "$t/runner.exit"
fi
for f in "$t/cases.out" "$t/compare.out"; do
    if test -f "$f"; then stat --printf='%n bytes=%s\n' "$f"; fi
done
