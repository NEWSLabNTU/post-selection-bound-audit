nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
ls near_r1; sha256sum near_r1/J2_s06.json near_r1/J2_s07.json near_r1/*/ROWS.json cause_r1/*/DETAIL.json 2>/dev/null
cut -c1-1200 near_r1/J2_s06.json; echo
ls -la packing_s06 packing_s07 packing_r1/full_s06 packing_r1/full_s07
cd ..; ls; ls supp01* 2>/dev/null | head -40
echo EP_END
