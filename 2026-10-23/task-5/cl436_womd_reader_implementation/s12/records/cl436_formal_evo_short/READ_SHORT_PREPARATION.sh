set -eu
t=/home/thsxw/cl436_womd_reader/formal_dev35_evo20_short01
if test -f "$t/audit/prepare.exit"; then
  printf 'prepare_exit='
  cat -- "$t/audit/prepare.exit"
  if test "$(cat -- "$t/audit/prepare.exit")" = 0; then
    tail -n 1 -- "$t/audit/prepare.out"
    sha256sum -- "$t/review/PREP_RECEIPT.json"
  else
    tail -n 12 -- "$t/audit/prepare.err"
    if test -s "$t/audit/import_capture.err"; then tail -n 8 -- "$t/audit/import_capture.err"; fi
  fi
else
  ps -o pid,ppid,stat,etime,comm --pid 1666916 --ppid 1666916 || test -f "$t/audit/prepare.exit"
fi
