set -eu
root=/home/thsxw/cl131/cl965_apply_entry/r1
for record in "$root/START_UTC" "$root/PLAN_SHA256" "$root/END_UTC" "$root/RC"; do
    if test -f "$record"; then printf '%s ' "${record##*/}"; cat "$record"; fi
done
for system in 20261006 20261007 20261008; do
    run="$root/s$system"
    if test ! -d "$run"; then continue; fi
    printf 'SYSTEM %s\n' "$system"
    for record in "$run/START_UTC" "$run/PRELAUNCH" "$run/public/CL965_R1_s$system/RECEIPT.json" "$run/END_UTC" "$run/RC"; do
        if test -f "$record"; then printf '%s ' "${record##*/}"; cat "$record"; fi
    done
done
