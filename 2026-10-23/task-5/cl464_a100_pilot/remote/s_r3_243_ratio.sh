nvidia-smi -L
P=/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2
command -v zstd pigz gzip; zstd --version; nproc; uptime
date -Iseconds
s=$(date +%s.%N)
n=$(nice -n 19 ionice -c2 -n7 zstd -T8 -3 -q -c "$P/0.h5" | wc -c)
e=$(date +%s.%N)
echo "zstd -3 -T8: raw=23854441378 compressed=$n secs=$(awk -v a=$s -v b=$e 'BEGIN{print b-a}') ratio=$(awk -v n=$n 'BEGIN{print 23854441378/n}')"
date -Iseconds; uptime
