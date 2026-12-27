"""Rehearsal jobs of the noise program: 32 fixed windows, card GPU1, seed 06, purpose check.  usage: python -B make_noise_jobs.py"""
import hashlib
import json
from pathlib import Path

H = Path(__file__).resolve().parent.parent
base = json.loads((H.parent / 'eval_4090_production_20261212/jobs/checks_gpu1/gpu1_formal_off_s06.json').read_text(encoding='utf-8'))
P, O = '/home/thsxw/mtr_eval_118_20261212/prod_r1', '/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212'
d = H / 'pkg/jobs'
d.mkdir()
order = []
for name, method, a, zero in (('n2_zero', 'N2', 0, True), ('n1_zero', 'N1', 0, True), ('n1_a0', 'N1', 0, False), ('n1b_a0', 'N1b', 0, False), ('n2_a1', 'N2', 1, False)):
    full = 'gpu1_noise_%s_s06' % name
    j = dict(base, kind='noise', method=method, amplitude_index=a, zero=zero, name=full, out='%s/%s' % (O, full), ctl='%s/ctl/%s' % (P, full), spool='%s/spool/%s' % (P, full))
    data = (json.dumps(j, indent=1, sort_keys=True) + '\n').encode()
    (d / (full + '.json')).write_bytes(data)
    order.append('%s %s' % (full, hashlib.sha256(data).hexdigest()))
(d / 'ORDER.txt').write_bytes(('\n'.join(order) + '\n').encode())
print('\n'.join(order))
