nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
date -Is
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
for j in prod_formal_s07 prod_formal_s08; do echo "== $j"; find $O/$j -type f -printf '%f %s %TY-%Tm-%TdT%TT\n' | sort -k3 > $HOME/mtr_eval_118_20261212/prod_r1/log/prod_s08_gpu1/list_$j.txt
 f=$HOME/mtr_eval_118_20261212/prod_r1/log/prod_s08_gpu1/list_$j.txt; wc -l < $f; head -4 $f; tail -3 $f; grep -c "\.npz\|\.safetensors\|\.bin" $f; awk '{s+=$2}END{printf "bytes %.0f\n",s}' $f; done
wc -l $O/prod_formal_s08/*.jsonl 2>/dev/null; tail -n 1 $O/prod_formal_s08/LEDGER.jsonl 2>/dev/null | cut -c1-300
free -g | sed -n 2p
echo ETA_END
