nvidia-smi -L >/dev/null
D=/tmp3/thsxw_wf/data/train-s02-batch-0001-wayformer-full-a2/0.h5
echo "--- sar load/cpu 17:05-17:20"
LC_ALL=C sar -q -s 17:05:00 -e 17:20:00 2>&1 | tail -8
LC_ALL=C sar -u -s 17:05:00 -e 17:20:00 2>&1 | tail -8
echo "--- O_DIRECT sequential read of 4 GiB at offsets 0 and 12 GiB (bypasses page cache)"
uptime
for skip in 0 768; do dd if=$D of=/dev/null bs=16M count=256 skip=$skip iflag=direct 2>&1 | tail -1; done
echo "--- O_DIRECT read with 4 parallel readers, 1 GiB each at different offsets"
s=$(date +%s.%N); for o in 128 384 640 896; do dd if=$D of=/dev/null bs=16M count=64 skip=$o iflag=direct 2>/dev/null & done; wait; e=$(date +%s.%N); awk -v a=$s -v b=$e 'BEGIN{printf "4 GiB in %.2f s = %.1f MB/s\n", b-a, 4294967296/(b-a)/1e6}'
free -b | head -2; uptime; nproc
