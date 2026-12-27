set -eu
date -Is
test "$(hostname)" = newslab-server139
test "$(id -un)" = thsxw
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
r=MT139-CL1311-07-a01
for f in "$r.CL1324/reserved/transfer" "$r.CL1324/reserved/HOLD" "$r/HOLD" "$r/EXIT" "$r/certificate_produce.exit" "$r/START.json" "$r/formal.json" "$r/release.json";do
test -f "$f" && test ! -L "$f" || exit 34
sha256sum "$f"
done
find "$r.CL1324/reserved" -mindepth 1 -maxdepth 1 -printf '%f\n'
for f in "$r.CL1323" "$r.CL1324/clearance.json" "$r.CL1324/reserved/issue08.once" "$r/COMMON_STOP" "$r.CL1330" MT_CL1330_07 MT139-CL1311-08-a01 /var/tmp/MT139-CL1311-08-a01 /mnt/wd/thsxw/MT139-CL1311-08-a01;do
test ! -e "$f" && test ! -L "$f" || exit 35
done
test -x /var/tmp/thsxw_mtr_womd07_139_20261210/runtime/bin/python
df -B1 /home/thsxw
grep '^MemAvailable:' /proc/meminfo
date -Is
