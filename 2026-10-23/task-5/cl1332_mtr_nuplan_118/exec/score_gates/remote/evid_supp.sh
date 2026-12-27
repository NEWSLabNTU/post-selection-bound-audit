nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
cd /home/thsxw/mtr_eval_118_20261212/prod_r1
ls cause_full_s06 cause_full_s07 | head -60
find cause_full_s06 cause_full_s07 -maxdepth 2 \( -name '*JUDGE*' -o -name '*SUMMARY*' -o -name 'MERGED*' -o -name 'RESULT*' -o -name 'CAUSE*' \) -size -3M -printf '%s ' -exec sha256sum {} \; | head -40
echo ES_END
