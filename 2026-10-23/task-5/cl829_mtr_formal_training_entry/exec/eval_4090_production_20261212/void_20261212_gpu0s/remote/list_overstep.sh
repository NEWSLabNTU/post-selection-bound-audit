nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
ps -o pid,etime,stat,args -p 704281 | cut -c1-160
echo "--- files written on 118 and the lab drive since 14:17, other than the approved GPU1 chain and the CPU noise test"
find $P $O -newermt "2026-12-12 14:17:00" -not -path "*gpu1_originals*" -not -path "*noise_all_r1*" -printf '%TH:%TM %s %p\n' 2>/dev/null | sort | head -60
(cd $P && sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_UNCHANGED)
sha256sum $P/tools/ledger_4090_r2.py $P/noise_r1/ledger_4090_r3.py $P/tools/chain_checks.sh
tail -n 2 $P/log/checks_gpu1/chain.log; tail -n 1 $P/log/checks_gpu1/gpu1_originals_s06.out | cut -c1-200
echo LIST_DONE
