set -u
echo "== nvidia-smi (first command)"
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
echo "== clock"; date '+%F %T %z'
echo "== df /home (bytes)"
free=$(df -B1 --output=avail /home | tail -1 | tr -d ' ')
echo "avail=$free"
# planned writes for seed 07: ledgers 19.40e9 + 19.46e9, run root up to 24e9 (06 measured 23.9e9), bundle < 0.1e9 -> 63e9
planned=63000000000
if [ "$free" -lt $((2*planned)) ]; then echo "STOP: planned writes exceed half the free space"; exit 3; fi
echo "== read-only probes for the disposition question"
ls -ld /tmp3 /tmp3/thsxw_wf 2>&1
command -v bwrap unshare 2>&1
echo "== create seed 07 root"
test ! -e /home/thsxw/cl812_s07_rehearsal_01 || { echo "STOP: root already exists"; exit 4; }
umask 077
mkdir /home/thsxw/cl812_s07_rehearsal_01
ls -ld /home/thsxw/cl812_s07_rehearsal_01
echo PRE_DEPLOY_OK
