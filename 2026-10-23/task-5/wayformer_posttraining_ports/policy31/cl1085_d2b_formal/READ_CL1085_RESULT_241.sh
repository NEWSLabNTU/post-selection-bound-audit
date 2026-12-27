set -eu
O=/home/thsxw/cl788/wayformer_nuplan_postfit_cl1025
L="$O/cl1083_formal_log_01"
D="$O/cl1083_formal_day_01"
F="$O/cl1083_formal_day_01_f1"
date -Is
save() {
 test -f "$1/$2" || { printf 'CL1085_ABSENT %s\n' "$1/$2"; return 0; }
 printf 'CL1085_FILE %s %s\n' "$2" "$(sha256sum -- "$1/$2" | cut -d' ' -f1)"
 if [ "$3" = copy ]; then
  printf 'CL1085_BYTES %s ' "$2"
  base64 -w0 -- "$1/$2"
  printf '\n'
 fi
}
for name in environment.txt exit_code.txt stdout.txt stderr.txt; do save "$L" "$name" copy; done
save "$D" OPEN_BOUNDARY.json copy
save "$D" DONE digest
for name in run_record.json internal_check.json compare.json; do save "$D" "$name" copy; done
for name in day_table.csv day_points.json; do save "$D" "$name" digest; done
for name in f1_results.json f1_summary.csv; do save "$F" "$name" copy; done
test ! -f "$F/DONE" || { printf 'CL1085_F1_DONE '; cat "$F/DONE"; }
