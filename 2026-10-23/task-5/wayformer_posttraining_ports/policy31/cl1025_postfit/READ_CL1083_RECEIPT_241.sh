set -eu
O=/home/thsxw/cl788/wayformer_nuplan_postfit_cl1025
T="$O/standin_cl1083_f7_token_01"
date -Is
for d in "$O/cl1083_checks_log_01" "$T/ok" "$T/nonzero"; do
 printf 'CL1083_RECEIPT %s\n' "$d"
 for f in stdout.txt stderr.txt exit_code.txt environment.txt; do
  if test -f "$d/$f"; then stat -c 'RECEIPT_FILE %n %s %y' "$d/$f"; else echo "ABSENT $f"; fi
 done
 if test -f "$d/exit_code.txt"; then printf 'CL1083_TERMINAL '; cat "$d/exit_code.txt"; fi
 printf '%s\n' 'STDOUT'; tail -n 120 "$d/stdout.txt"
 printf '%s\n' 'STDERR'; tail -n 50 "$d/stderr.txt"
 if test -f "$d/environment.txt"; then grep -E '^(COMMAND|PYTHON|STDOUT|STDERR|RETURN)=' "$d/environment.txt" || :; grep '^COMMAND ' "$d/environment.txt" || :; fi
done

