set -euo pipefail
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
cd /home/thsxw/cl1330_ndp_s5_a02
test "$(pwd -P)" = /home/thsxw/cl1330_ndp_s5_a02
date -Ins
cat cal.1.P0.0.0.used
test "$(sha256sum grant.json | cut -d' ' -f1)" = 6be9c75ba6d106844fc32fe442f080c70c1236b73587219e97b9bfcf937d8175
cat timing.jsonl
if test -f exit.rc; then
  echo EXIT
  cat exit.rc
  sha256sum timing.jsonl exit.rc cal.1.P0.0.0.used
else
  ps -p 457032 -o pid,ppid,state,psr,ni,etime,time,rss,comm || true
fi
