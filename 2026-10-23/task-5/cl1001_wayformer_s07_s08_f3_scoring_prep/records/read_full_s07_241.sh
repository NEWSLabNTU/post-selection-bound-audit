set -u
# CL1001: read-only. Full 07 P4 outputs (chain c1 + scoring s1) for the P5 evidence, plus the 08 chain log.
nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
date '+%F %T'
E=/home/thsxw/cl812_s07_rehearsal_01/cl1001_exec
echo "== CHAIN_s07_c1.log"; cat $E/CHAIN_s07_c1.log
for n in check_inputs prod_a1 check_a1 fixture refusals; do echo "== s07_c1_$n.out"; cut -c1-600 $E/s07_c1_$n.out; done
echo "== SCORE_s07_s1.log"; cat $E/SCORE_s07_s1.log
echo "== BWRAP_CMD_s07_s1.txt"; cat $E/BWRAP_CMD_s07_s1.txt
for n in disposition_before score disposition_after check_rehearsal; do echo "== s07_s1_$n.out"; cut -c1-600 $E/s07_s1_$n.out; done
test -e /tmp3 && echo TMP3_PRESENT || echo TMP3_ABSENT
echo "== 08 CHAIN_s08_c1.log"; cat /home/thsxw/cl812_s08_rehearsal_01/cl1001_exec/CHAIN_s08_c1.log
