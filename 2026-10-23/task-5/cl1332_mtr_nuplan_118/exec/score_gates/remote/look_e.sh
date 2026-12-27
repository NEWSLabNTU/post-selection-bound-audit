nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# read-only: one short status of everything of mine on 118
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
G=$P/score_gates_r2
L=$P/log/checks_gpu1_s08_w2
date -Is; free -g | sed -n 2p
echo "== 08"; tail -n 5 $L/chain.log; F=$(ls -t $L/*.out | head -1); echo "$F"; tail -n 2 $F | cut -c1-300; tail -n 3 $P/diag_64_s08_w2/RUN.log 2>/dev/null; ls $L | tr '\n' ' '
for J in gpu1_formal_perm_s08 gpu1_formal_batch64_s08 gpu1_future1_s08 gpu1_originals_s08; do D=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/$J; [ -d $D ] && echo "$J $(ls $D | wc -l) files"; done
echo "== near"; grep -v SELF $G/near_r1/run2.log; ls $G/near_r1/f2_s06 | grep -c part_
echo "== t3"; cat $G/t3_r1/run.log | tail -n 3; ls $G/t3_r1; ls -la $G/t3_r1/s06 | tail -n 5; ps -u "$(id -u)" -o pid,etimes,time,args | grep "t3_mtr.py" | grep -v grep | cut -c1-110
echo "== packing"; tail -qn 1 $G/packing_r1/full_s0?.out | cut -c1-200
echo "== mine on the card"; nvidia-smi --query-compute-apps=pid,used_memory,gpu_uuid --format=csv,noheader | grep GPU-911e | while IFS=', ' read p m u r; do echo "$p $m MiB $(ps -o user=,etimes=,args= -p $p | cut -c1-130)"; done
echo LOOK_DONE
