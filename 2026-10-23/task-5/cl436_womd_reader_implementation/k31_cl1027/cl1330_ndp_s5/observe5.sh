set -euo pipefail
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
cd /home/thsxw/cl1330_ndp_s5
test "$(pwd -P)" = /home/thsxw/cl1330_ndp_s5
date -Ins
cat cal.1.P0.0.0.used
test "$(sha256sum grant.json | cut -d' ' -f1)" = 7d13da737f66c07ba9329c6fa4eed830537c7845f73fff2eac023fd1a1170bdb
cat timing.jsonl
if test -f exit.rc; then
  echo EXIT
  cat exit.rc
  sha256sum timing.jsonl exit.rc cal.1.P0.0.0.used
else
  ps -p 455606 -o pid,ppid,state,psr,ni,etime,time,rss,comm || true
fi
