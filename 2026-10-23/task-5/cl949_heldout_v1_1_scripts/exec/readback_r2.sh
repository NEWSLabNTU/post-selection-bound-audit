set -eu
cd /home/thsxw/cl131/cl887_flip_overlap/cl949/r2
date -Iseconds
printf 'started='; cat started
printf 'supervisor='; cat supervisor.pid
if test -f done; then
  printf 'done='; cat done
  printf 'rc='; cat run.rc
  for name in r2 r1; do
    if test -f "$name.rc"; then
      printf '%s_rc=' "$name"; cat "$name.rc"
      cat "$name.time"
      tail -n 15 "$name.stderr"
    fi
  done
  sha256sum displacement.py prelabel.py postlabel.py bands.py run_r1.py run_r2_r2.py
  for product in R2.jsonl R1.json; do
    if test -s "$product"; then
      sha256sum "$product"
      printf 'BEGIN %s\n' "$product"
      base64 -w0 "$product"
      printf '\nEND %s\n' "$product"
    fi
  done
else
  if ps -p "$(cat supervisor.pid)" -o pid=,stat=,etime=,comm=; then :; else printf 'supervisor missing\n'; fi
fi
