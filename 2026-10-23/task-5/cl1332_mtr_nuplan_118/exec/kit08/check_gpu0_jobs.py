"""The seed-08 jobs of the two-card control against the pair of seed 06 that was really run (checks_gpu1 / checks_gpu0): the same fields must differ between the cards.
usage: python -B check_gpu0_jobs.py SEED_DIR"""
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
J6 = H.parents[2] / 'cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/jobs'
W2 = H.parents[1] / 'jobs_w2'
S = Path(sys.argv[1])
load = lambda p: json.loads(Path(p).read_text(encoding='utf-8'))
G0, G1 = 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151', 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
ok = []


def diff(a, b):
    return {k: (a.get(k), b.get(k)) for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)}


def check(name, good, seen=''):
    ok.append(bool(good))
    print('PASS' if good else 'FAIL', name, '' if good else seen)


for x in ('formal_off', 'cert_off'):
    a6, b6 = load(next(J6.glob('checks_gpu1/gpu1_%s_s06.json' % x))), load(next(J6.glob('checks_gpu0/gpu0_%s_s06.json' % x)))
    a8, b8 = load(S / 'jobs' / ('gpu1_%s_s08.json' % x)), load(S / 'jobs' / ('gpu0_%s_s08.json' % x))
    d6, d8 = diff(a6, b6), diff(a8, b8)
    check('%s: the same fields differ between the cards in seed 06 and seed 08: %s' % (x, ' '.join(d8)), set(d6) == set(d8), '%s | %s' % (sorted(d6), sorted(d8)))
    check('%s: cards' % x, d8['gpu_uuid'] == (G1, G0) and d6['gpu_uuid'] == (G1, G0))
    check('%s: packing, batch, windows as in seed 06' % x, all(b6[k] == b8[k] for k in ('packing', 'batch', 'selection', 'windows_sha256') if k in b6))
    a7 = load(W2 / ('gpu1_formal_off_s07.json')) if x == 'formal_off' else b6          # formal: two workers since seed 07 (shared card), seed 06 had three; certificate: eight in both
    check('%s: %d workers, as on GPU1 in this seed and as in %s' % (x, b8['workers'], 'the seed-07 check' if x == 'formal_off' else 'seed 06'), b8['workers'] == a8['workers'] == a7['workers'])
c = load(S / 'jobs/prod_certificate_s08.json')
f0, f1 = (S / ('payload/EVAL_08_118_GPU%d.json' % i) for i in (0, 1))
e = diff(load(f1), load(f0))
check('the two model configurations differ in the card alone', len(e) == 1 and G1 in str(list(e.values())[0][0]) and str(list(e.values())[0][0]).replace(G1, G0) == str(list(e.values())[0][1]), str(e)[:400])
check('the certificate names GPU0 as second card with the configuration of the GPU0 checks', c['gpu_uuid'] == G1 and c['second_card']['gpu_uuid'] == G0 and c['second_card']['formal_config_sha256'] == load(S / 'jobs/gpu0_cert_off_s08.json')['formal_config_sha256']
      and c['second_card']['workers'] == c['workers'] == 8)
check('the formal ledger names no second card', 'second_card' not in load(S / 'jobs/prod_formal_s08.json'))
print('ALL_HOLD' if all(ok) else 'NOT_ALL', '%d of %d' % (sum(ok), len(ok)))
