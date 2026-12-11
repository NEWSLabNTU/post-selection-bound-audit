set -eu
cd /home/thsxw/cl131/cl887_flip_overlap/cl900
date -Iseconds
printf 'started='; if test -f started; then cat started; else printf 'pending\n'; fi
printf 'supervisor='; cat supervisor.pid
if test -f done; then
  printf 'done='; cat done
  printf 'rc='; cat run.rc
  cat run.time
  sha256sum excess_displacement.py preread_resolution.py run.sh results.json run.stderr
  tail -n 16 run.stderr
  if test "$(cat run.rc)" = 0; then
    printf 'RESULT_BASE64_BEGIN\n'
    base64 -w0 results.json
    printf '\nRESULT_BASE64_END\n'
  fi
else
  if ps -p "$(cat supervisor.pid)" -o pid=,stat=,ni=,etime=,comm=; then :; else printf 'supervisor missing\n'; fi
  if test -f run.stderr; then tail -n 6 run.stderr; fi
fi
