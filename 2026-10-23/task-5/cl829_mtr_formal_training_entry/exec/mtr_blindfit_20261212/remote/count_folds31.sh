nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
cat > /home/thsxw/cl829_mtr_policy/blindfit_r2/tmp/count_folds31.py <<'PYEND'
"""31-slot fold counts twice: from the accepted history-cache index, and from the feature table.  No label is read."""
import csv, hashlib, json
C = '/home/thsxw/cl788/full01_20261130_s05/full/cache/INDEX.json'
B = '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/'
WANT = {C: '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d', B + 'features/MANIFEST.json': '47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267'}
for p, h in WANT.items():
    print('SHA', hashlib.sha256(open(p, 'rb').read()).hexdigest() == h, p)
man = json.load(open(B + 'features/MANIFEST.json'))
raw = open(B + 'features/eval_windows.csv', 'rb').read()
print('EVAL_CSV', hashlib.sha256(raw).hexdigest() == man['eval_windows.csv']['sha256'])
print('FOLDS_CSV', hashlib.sha256(open(B + 'folds.csv', 'rb').read()).hexdigest())
fold = {r['vehicle_day']: int(r['fold']) for r in csv.DictReader(open(B + 'folds.csv', newline='', encoding='utf-8'))}
def table(rows):
    out = []
    for a in range(5):
        w = [r for r in rows if r[0] == a]
        out.append([len({r[1] for r in w}), len({r[2] for r in w}), len(w), sum(r[3] for r in w)])
    return out
index = json.load(open(C))['windows']
one = table([(fold[w['vehicle_day']], w['vehicle_day'], w['key']['recording_id'], int(len(w['candidate_ids']) > 0)) for w in index])
two = table([(int(r['fold']), r['vehicle_day'], r['recording_id'], int(r['replaceable'])) for r in csv.DictReader(raw.decode('utf-8').splitlines())])
print('FROM_INDEX', json.dumps(one)); print('FROM_FEATURES', json.dumps(two)); print('EQUAL', one == two, [sum(x[k] for x in one) for k in range(4)])
PYEND
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl829_mtr_policy/blindfit_r2/tmp/count_folds31.py
tail -n 3 /home/thsxw/cl829_mtr_policy/blindfit_r2/unit.log | cut -c1-200
