# read-only, 241: the certificate twin of seed 06, the zero instances, the curve rows on GPU0, both cards
echo "READ_START $(date -Iseconds)"; R=/home/thsxw/mtr_formal_241/cl1138_gpu1
for w in run_s06 run_s06_gpu0 run_s06_gpu1b; do tail -n 3 $R/$w/queue.log | cut -c1-330 | sed "s/^/Q_$w /"; done
L=$(ls -t $R/run_s06/logs/06_order_certificate_*.log 2>/dev/null | head -n 1); [ -n "$L" ] && echo "TWIN $(grep -E '^ORDER_' $L | tail -n 1 | cut -c1-300)"
[ -f $R/pos06/rows.log ] && tail -n 4 $R/pos06/rows.log | cut -c1-330 | sed 's/^/POS /'
l=$(ls -t $R/run_s06*/logs/06_seg_*.log $R/pos06/run/logs/06__*.log 2>/dev/null | head -n 2); for f in $l; do echo "-- $(basename $f) $(grep -E '^NOISE_(PROGRESS|END)' $f | tail -n 1 | cut -c1-300)"; done
[ -f $R/run_s06/STOP_ALL ] && echo "STOP_ALL there"; pgrep -u thsxw -af 'cl1005_multiobj/[w]omd' | head -n 2 | cut -c1-150
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; df -B1 --output=avail,target /home | tail -n 1; echo "READ_END $(date -Iseconds)"
