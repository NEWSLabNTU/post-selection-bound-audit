nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
cd /home/thsxw/cl131/planted_signal_cl739/s12_final2b || exit 1
date -Iseconds
cat logs/run_final.status
ps -p "$(cat run.pid)" -o pid,stat,etime,comm
for f in logs/tests_supp11.log logs/faults.log logs/s12_final2b_P.stderr logs/s12_final2b_G.stderr logs/launch.log; do
  if test -f "$f"; then echo "$f"; tail -c 650 "$f"; echo; fi
done
