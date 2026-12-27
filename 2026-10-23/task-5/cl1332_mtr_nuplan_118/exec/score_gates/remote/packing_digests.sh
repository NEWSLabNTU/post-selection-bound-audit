nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
sha256sum packing_s06/RECEIPT.json packing_s07/RECEIPT.json 2>&1; ls -d *pack* 2>/dev/null
echo PACKDIG_END
