nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: shape of one development model input and of the order list; the MTR code that reads the slot arrays
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'EOF_P'
import json, sys
sys.path.insert(0, '.')
import gate_evidence_mtr as G
IN = '/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/'
rows = [json.loads(x) for x in open(IN + 'WINDOWS.jsonl', encoding='utf-8')]
print({k: str(v)[:90] for k, v in rows[0].items()})
o = json.load(open('B10_ORDERS.json')); p = o['production']
print({k: str(v)[:100] for k, v in o.items() if k != 'production'}, len(p['actions']), list(p['actions'].items())[0])
m, s0, c = G.load_history(IN + 'windows', rows[0])
print({k: str(v)[:160] for k, v in m.items()})
print({f: (s0[f].shape, str(s0[f].dtype)) for f in s0}, {f: c[f].shape for f in c})
EOF_P
grep -n "obj_trajs_last_pos\|obj_trajs_pos\|obj_trajs_mask\|'obj_trajs'" -r /home/thsxw/cl820/cl823/src/unitraj/models/mtr/*.py | cut -c1-190 | head -30
echo PEEK_DONE
