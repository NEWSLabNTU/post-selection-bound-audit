nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: is the Lab Drive slow per stream or in total?  One stream, then a second read of the same file, then 24 streams of other files for 20 s
D=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_certificate_s07/w
mapfile -t F < <(ls $D | tail -n 60)
ls -la $D/${F[0]} | awk '{print "bytes", $5}'
grep labdrive_home /proc/mounts | cut -c1-300
t0=$(date +%s.%N); timeout 25 cat $D/${F[0]} | wc -c; t1=$(date +%s.%N); timeout 25 cat $D/${F[0]} | wc -c; t2=$(date +%s.%N)
echo "one stream $(echo "$t1 - $t0" | bc) s, same file again $(echo "$t2 - $t1" | bc) s"
for i in $(seq 1 24); do ( timeout 20 cat $D/${F[$i]} | wc -c ) & done | awk '{s+=$1} END {print "24 streams, 20 s:", s/1e6, "MB,", s/2e7, "MB/s"}'
nproc; uptime | sed 's/.*load/load/'
echo TEST_DONE
