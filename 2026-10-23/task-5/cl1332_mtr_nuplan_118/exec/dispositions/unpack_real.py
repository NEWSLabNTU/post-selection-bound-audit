import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent
rec = H.parents[2] / 'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_dispositions_02.txt'
for line in rec.read_text(encoding='utf-8').splitlines():
    if line.startswith('HEX '):
        _, s, name, data = line.split(' ')
        d = H / 'real' / ('s' + s)
        d.mkdir(parents=True, exist_ok=True)
        b = bytes.fromhex(data)
        (d / name).open('xb').write(b)
        print(hashlib.sha256(b).hexdigest(), 's' + s, name)
