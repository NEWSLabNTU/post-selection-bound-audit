set -eu
O=/home/thsxw/cl788/wayformer_nuplan_postfit_cl1025
L="$O/cl1078_prelaunch_log_01"
date -Is
for n in stdout.txt stderr.txt exit_code.txt; do
 if test -f "$L/$n"; then stat -c 'LOG %n %s %y' "$L/$n"; else printf 'ABSENT %s\n' "$n"; fi
done
if test -f "$L/exit_code.txt"; then
 printf 'CL1078_DETACHED_RETURN '; cat "$L/exit_code.txt"
 printf '%s\n' CL1078_STDOUT; tail -n 150 "$L/stdout.txt"
 printf '%s\n' CL1078_STDERR; tail -n 100 "$L/stderr.txt"
else
 ps -p 2391749 -o pid=,stat=,ni=,comm=,etime= || :
 sed -n '1,45p' "$L/stdout.txt"
 tail -n 12 "$L/stderr.txt"
fi

