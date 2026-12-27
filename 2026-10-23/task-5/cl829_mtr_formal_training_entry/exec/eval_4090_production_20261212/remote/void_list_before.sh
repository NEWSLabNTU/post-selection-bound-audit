nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
for x in $P/jobs/checks_gpu0s $P/tools/ledger_4090_r4.py $P/tools/chain_checks_r2.sh $P/log/checks_gpu0s $P/ctl/gpu0_formal_off_w1_s06 $P/ctl/gpu0_cert_off_s06 $P/spool/gpu0_formal_off_w1_s06 $P/spool/gpu0_cert_off_s06 $O/gpu0_formal_off_w1_s06 $O/gpu0_cert_off_s06; do
  test -e $x && echo "EXISTS $x" || echo "ABSENT $x"
done
ls -d $P/ctl/gpu0* $P/spool/gpu0* $P/log/*gpu0* $P/jobs/*gpu0* $O/gpu0* 
ls /home/thsxw/mtr_eval_118_20261212 /home/thsxw/labdrive_home/mtr_formal/nuplan
stat -c '%d %n' $P/ctl $P/log /home/thsxw/mtr_eval_118_20261212 $O /home/thsxw/labdrive_home/mtr_formal/nuplan
echo "--- my processes that still name these"
ps -u "$(id -un)" -o pid,args | grep "gpu0s\|gpu0_cert\|gpu0_formal" | grep -v grep | cut -c1-200
echo "--- DenseTNT 08 folder, names only"
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0
ls -la --time-style=+%H:%M:%S $D | head -60
ls -l /proc/704281/fd 2>/dev/null | grep -v "socket\|pipe\|anon\|nvidia\|/dev/" | awk '{print $NF}' | head -20
echo LIST_DONE
