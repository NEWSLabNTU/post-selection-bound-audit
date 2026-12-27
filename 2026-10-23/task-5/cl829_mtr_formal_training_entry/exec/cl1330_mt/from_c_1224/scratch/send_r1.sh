set -eu
umask 077
date -Is
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
d=/home/thsxw/MT_CL1330_08B_WALK_r1
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
test ! -e "$d" && test ! -L "$d"
test "$(df -B1 --output=avail /home/thsxw | tail -n 1)" -gt 60000000000
test "$(awk '/^MemAvailable:/{print $2}' /proc/meminfo)" -gt 25000000
test "$(sha256sum /var/tmp/thsxw_mtr_womd07_139_20261210/runtime/bin/python3.10 | cut -c1-64)" = 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8
mkdir -m 700 "$d"
cd "$d"
tar -xf -
test "$(sha256sum KIT.sha256 | cut -c1-64)" = 77a68f774a40946e3ff2dfb8b9c61cf6d8792cbc52ee94c7aeadbe2e3e4b3bd2
sha256sum --quiet -c KIT.sha256
echo PLACED
timeout -k 10 700 env -i HOME=/home/thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 PYTHONNOUSERSITE=1 CUDA_VISIBLE_DEVICES= /usr/bin/nice -n 19 /usr/bin/ionice -c 3 /var/tmp/thsxw_mtr_womd07_139_20261210/runtime/bin/python -B "$d/exec/cl1330_mt/tail08/walk139/on139.py" "$d" </dev/null || echo WALK_RC $?
cat RESULT
du -s -B1M . | cut -f1
date -Is

