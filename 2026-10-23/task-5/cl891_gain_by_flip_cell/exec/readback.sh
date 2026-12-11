set -eu
cd /home/thsxw/cl131/cl887_flip_overlap/cl891
date -Iseconds
printf 'started='; if test -f started; then cat started; else printf 'pending\n'; fi
printf 'supervisor='; cat supervisor.pid
if test -f done; then
  printf 'done='; cat done
  printf 'rc='; cat run.rc
  cat run.time
  sha256sum gain_by_flip_cell.py count_overlap_r2.py input_hashes.json RESULTS_CL887.json RESULTS_CL891.json run.sh run.stderr
  tail -n 16 run.stderr
  if test "$(cat run.rc)" = 0; then
    sha256sum WINDOWS_CL891.csv
    printf 'RESULTS_CL891.json_BASE64_BEGIN\n'
    base64 -w0 RESULTS_CL891.json
    printf '\nRESULTS_CL891.json_BASE64_END\nWINDOWS_CL891.csv_GZIP_BASE64_BEGIN\n'
    gzip -n -c WINDOWS_CL891.csv | base64 -w0
    printf '\nWINDOWS_CL891.csv_GZIP_BASE64_END\n'
  fi
else
  if ps -p "$(cat supervisor.pid)" -o pid=,stat=,ni=,etime=,comm=; then :; else printf 'supervisor missing\n'; fi
  if test -f run.stderr; then tail -n 5 run.stderr; fi
fi
