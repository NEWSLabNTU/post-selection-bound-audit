# CL447 supplement 13: read-only status of the probe on 241
nvidia-smi -L
O=/mnt/evo/thsxw/cl447_s13/runs/eq0001
for i in $(seq 1 28); do test -e $O/state && break; sleep 10; done
date -Iseconds
echo "precheck $(cat $O/precheck_start) .. $(cat $O/precheck_end 2>/dev/null)"
echo "write $(cat $O/write/start 2>/dev/null) .. $(cat $O/write/end 2>/dev/null) rc=$(cat $O/write/rc 2>/dev/null)"
echo "compare $(cat $O/compare_start 2>/dev/null) .. $(cat $O/compare_end 2>/dev/null) rc=$(cat $O/compare.rc 2>/dev/null)"
echo "state=$(cat $O/state 2>/dev/null)"
tail -1 $O/write/supervisor.stdout | cut -c1-300
du -sb /mnt/evo/thsxw/cl447_s13/mnt_disk1/thsxw/cl447_wayformer_h5/h5 2>/dev/null
