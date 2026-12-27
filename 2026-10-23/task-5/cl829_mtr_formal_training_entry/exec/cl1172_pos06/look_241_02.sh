# read-only, 241: is the certificate twin of seed 06 moving (files written, CPU time), who is on which card
echo "READ $(date -Iseconds)"; R=/home/thsxw/mtr_formal_241/cl1138_gpu1
ls -lt --time-style=full-iso $R/run_s06/logs | head -n 4 | cut -c20-140; tail -n 3 $R/run_s06/logs/06_order_certificate_01.log | cut -c1-300
for d in $R/out/s06_ordercert* $R/out/s06_order*; do [ -d $d ] && echo "DIR $d $(find $d -type f -newermt '-10 minutes' | wc -l) files written in 10 min, $(du -sb $d | cut -f1) bytes"; done
find $R/out $R/run_s06 -type f -newermt '-5 minutes' -printf '%TT %s %p\n' 2>/dev/null | sort | tail -n 6 | cut -c1-200
ps -o pid,etime,time,args -u thsxw | grep -E "[o]rder_ledger|[p]os_queue|[z]ero_share|cl1005_multiobj/[w]omd" | cut -c1-230
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader | while IFS=, read -r g p m; do echo "CARD ${g:0:12} $p $m $(ps -o user=,etime=,args= -p $p | cut -c1-140)"; done; echo "READ_END $(date -Iseconds)"
