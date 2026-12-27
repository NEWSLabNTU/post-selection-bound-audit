set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
cd /home/thsxw/MT139-CL1311-07-a01.CL1330_08
test "$(pwd -P)" = /home/thsxw/MT139-CL1311-07-a01.CL1330_08
date -Is
test ! -e parent.exit
test ! -s parent.errors
test ! -e journal/HOLD
test ! -e reserved/HOLD
test ! -e reserved/issue08.once
test "$(sha256sum reserved/transfer|cut -c1-64)" = ba93a716e61256f628c1a990af3cb9f9784c4c5959c0924dfb4c8bff2493ec6c
cat reserved/challenge
sha256sum reserved/challenge journal/event journal/review07.json reserved/transfer
nvidia-smi -i 0 --query-gpu=index,uuid,driver_version,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader,nounits | awk 'END{print "apps", NR}'
df -B1 --output=source,avail,iavail,target /var/tmp /home/thsxw /mnt/wd/thsxw
awk '/^MemAvailable:/{print}' /proc/meminfo
cut -d' ' -f1-3 /proc/loadavg
nproc
date -Is
