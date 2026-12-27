nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
sha256sum writeback_r1/T3_LIST.json writeback_r2/T3_LIST.json
/home/thsxw/cl820/cl823/venv/bin/python -B -c "
import json,hashlib
d=json.load(open('writeback_r2/T3_LIST.json'))
print('CANON', hashlib.sha256(json.dumps(d,sort_keys=True).encode()).hexdigest(), len(d['windows']))"
tail -n 1 map_ties_r3/run.out | cut -c1-3300
tail -n 3 /home/thsxw/mtr_eval_118_20261212/prod_r1/diag_64_s08_w2/RUN.log
echo LD_END
