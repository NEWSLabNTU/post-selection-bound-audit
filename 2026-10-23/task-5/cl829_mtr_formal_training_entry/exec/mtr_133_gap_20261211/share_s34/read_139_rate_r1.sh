# reading only, on 139: how many windows of the two first own segments were written in each ten minutes, and the bytes of arm n1 (rows go with bytes). Ends at once.
echo "READ_START $(date -Iseconds)"
for g in seg_0000_0750 seg_0750_1500; do D=/mnt/wd/thsxw/thsxw_mtr_womd06_139_curves_20261212/reg_0p1m/$g; echo "SEG $g files $(ls $D/n1 | wc -l)"
  find $D/n1 -type f -printf '%TH:%TM %s\n' | awk '{k=substr($1,1,4)"0"; n[k]++; b[k]+=$2} END{for(k in n) print "RATE", k, n[k], b[k]}' | sort; done
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; tail -n 1 /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212/queue.log | cut -c1-200
echo "READ_END $(date -Iseconds)"
