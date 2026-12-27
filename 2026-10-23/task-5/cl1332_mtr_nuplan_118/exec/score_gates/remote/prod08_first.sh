nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
date -Is
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_formal_s08
ps -u thsxw -o pid,ppid,lstart,etimes,args | grep "[c]hain_prod_s08\|[r]eadback_s08\|[a]fter_prod_s08\|[l]edger_4090_s08_pc.py" | cut -c1-190
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
tail -n 3 $P/log/prod_s08_gpu1/prod_formal_s08.out | cut -c1-400
[ -s $P/log/prod_s08_gpu1/prod_formal_s08.err ] && tail -c 500 $P/log/prod_s08_gpu1/prod_formal_s08.err
n() { find $P/spool/prod_formal_s08 $O -type f 2>/dev/null | wc -l; }
a=$(n); s=$(du -sb $P/spool/prod_formal_s08 $O 2>/dev/null | awk '{x+=$1}END{print x}'); sleep 40; b=$(n); t=$(du -sb $P/spool/prod_formal_s08 $O 2>/dev/null | awk '{x+=$1}END{print x}')
echo "files $a -> $b bytes $s -> $t in 40 s"
cat $P/log/prod_s08_gpu1/chain.log; cat $P/log/prod_s08_gpu1/after.log
awk '/^MemAvailable:/{printf "mem GiB %d\n", $2/1048576}' /proc/meminfo
echo FIRST_END
