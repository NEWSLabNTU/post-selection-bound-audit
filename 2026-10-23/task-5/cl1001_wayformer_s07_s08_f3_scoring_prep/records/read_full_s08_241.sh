set -u
# CL1001: read-only. Full 08 P4 outputs (chain c1 + scoring s1) for the P5 evidence (same form as read_full_s07_241.sh b11c0d6c).
nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
date '+%F %T'
E=/home/thsxw/cl812_s08_rehearsal_01/cl1001_exec
echo "== CHAIN_s08_c1.log"; cat $E/CHAIN_s08_c1.log
for n in check_inputs prod_a1 check_a1 fixture refusals; do echo "== s08_c1_$n.out"; cut -c1-600 $E/s08_c1_$n.out; done
echo "== SCORE_s08_s1.log"; cat $E/SCORE_s08_s1.log
echo "== BWRAP_CMD_s08_s1.txt"; cat $E/BWRAP_CMD_s08_s1.txt
for n in disposition_before score disposition_after check_rehearsal; do echo "== s08_s1_$n.out"; cut -c1-600 $E/s08_s1_$n.out; done
test -e /tmp3 && echo TMP3_PRESENT || echo TMP3_ABSENT
