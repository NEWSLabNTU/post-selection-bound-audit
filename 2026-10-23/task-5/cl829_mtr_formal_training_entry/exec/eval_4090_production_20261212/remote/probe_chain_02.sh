nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read only: how DenseTNT 08 marks its end, and where the double precision verdicts are
date -Is
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202
ls -la --time-style=full-iso $D/dense08_handoff_20261212 | cut -c1-200
tail -n 5 $D/dense08_handoff_20261212/*.log 2>/dev/null | cut -c1-600
sed -n 1,200p $D/dense08_handoff_20261212/handoff118_08.py
ls -la --time-style=full-iso $D/formal_20261008_gpu0 | cut -c1-180 | tail -40
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
for d in diag_64 diag_64b diag_64k7; do echo "== $d"; ls -la $P/$d | cut -c1-140; done
grep -H "VERDICT\|^PASS F\|^FAIL F" $P/diag_64*/*.txt $P/diag_64*/*.log 2>/dev/null | cut -c1-260
