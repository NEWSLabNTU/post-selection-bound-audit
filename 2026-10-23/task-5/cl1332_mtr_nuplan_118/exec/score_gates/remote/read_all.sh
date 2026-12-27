nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: every stored result of the label-free checks of 06 and 07, one tagged line each; "not finished" when the file is not there
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
G=$P/score_gates_r2
one() { # tag file prefix
  L=$(grep -h "^$3 {" $2 2>/dev/null | tail -n 1)
  if [ -n "$L" ]; then echo "$1 ${L#$3 }"; else echo "$1 not finished"; fi; }
date -Is
one "CAUSE 06" $G/local_r1/cause2_s06.txt B10_CAUSE
one "CAUSE 07" $G/local_r1/cause_s07.txt B10_CAUSE
one "GEO 06+07" $G/near_r1/geo.txt NEIGHBOURS
one "FWD 06" $G/near_r1/f2_s06.txt NEIGHBOURS
one "FWD 07" $G/near_r1/f2_s07.txt NEIGHBOURS
one "NEAR 06" $G/near_r1/j2_s06.txt B10_NEIGHBOURS
one "NEAR 07" $G/near_r1/j2_s07.txt B10_NEIGHBOURS
one "T3 06" $G/t3_r1/s06.txt T3
one "T3 07" $G/t3_r1/s07.txt T3
one "PACKING 06" $G/packing_r1/full_s06.out PACKING
one "PACKING 07" $G/packing_r1/full_s07.out PACKING
one "WRITEBACK 07" $G/writeback_r1/s07.txt WRITEBACK
echo "PACKING_PROGRESS $(tail -qn 1 $G/packing_r1/full_s06.out | cut -c1-60)"
sha256sum $G/near_r1/geo/ROWS.json $G/near_r1/f2_s0?/ROWS.json $G/cause_r1/cause_s0?/ROWS.json $G/near_r1/J2_s0?.json $G/near_r1/neighbours.py $G/packing_r1/full_s0?/RECEIPT.json 2>/dev/null | sed "s#$G/##"
echo READ_ALL_DONE
