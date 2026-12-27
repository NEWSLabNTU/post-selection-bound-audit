nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
ls
find . -maxdepth 4 \( -name 'SUMMARY.json' -o -name 'DETAIL.json' -o -name 'RANK*.json' -o -name 'RECEIPT.json' -o -name 'JUDGE*' -o -name 'CAUSE*' -o -name 'GEOM*' -o -name 'FORWARD*' -o -name 'B10_*' \) -printf '%s ' -exec sha256sum {} \;
tail -n 2 writeback_r2/run.log writeback_r1/run.log
echo EL_END
