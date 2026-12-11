"""CL612 local test: the STAND-IN verdict file the init-records judge reads in the local test, made from the fixture of
cases_init_cl612.json in the line format of the 11-22 rebuild's verdict_AB.txt.  Not a measurement; the real judging passes verdict_AB.txt
and its bound SHA.

usage: python -I -B make_standin_verdict_init_cl612.py CASES_JSON OUT"""
import hashlib, json, sys

fx = json.load(open(sys.argv[1], encoding='utf-8'))['fixture']
sha = lambda b: hashlib.sha256(b).hexdigest()
P = sha(json.dumps(dict((n, sha(v.encode())) for n, _k, _s, v in fx['entries']), sort_keys=True).encode())
S = sha(fx['state_bytes'].encode())
rows = ['# CL612 local test: STAND-IN for checks/20261122_cl526/records/rebuild_01/verdict_AB.txt, made from the test fixture; not a measurement.']
for tag in ('seed2', 'mx_v2', 'my'):
    rows.append('RECORD %s cpu_capability=STANDIN torch=standin num_threads=1 mkl=False param_bytes_sha256=%s initial_model_state_sha256=%s '
                'torch_state_after_model=%s' % (tag, P, S, '0' * 64))
data = ('\n'.join(rows) + '\n').encode('ascii')
open(sys.argv[2], 'xb').write(data)
print('STANDIN_VERDICT %s param_bytes_sha256=%s initial_model_state_sha256=%s sha256=%s' % (sys.argv[2], P, S, sha(data)))
