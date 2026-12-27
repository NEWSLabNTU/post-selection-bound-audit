nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
cd $P/cause_full_s08
echo "== PLAN.out"; cat PLAN.out
echo "== ORDER"; cat ORDER.txt
echo "== RUN.log"; cat RUN.log
echo "== PART_00.0.err"; cat PART_00.0.err
echo "== err digests"; sha256sum PART_*.err | cut -c1-16,65-
echo "== PART outs"; cat PART_*.out
echo "== MERGE"; cat MERGE.out
echo "== JUDGE"; cat JUDGE_FULL.out
echo "== digests"; sha256sum DIAG64_FULL.json PLAN.json JUDGE_FULL.out MERGE.out RUN.log *.py run.sh ../full_compare_s08/* $P/log/prod_s08_gpu1/READBACK_*.json
echo "== readback"; cat $P/log/prod_s08_gpu1/READBACK_prod_*_s08.out | cut -c1-1500
echo "== results"; grep -h ^RESULT $P/log/prod_s08_gpu1/prod_*_s08.out
echo READ_END
