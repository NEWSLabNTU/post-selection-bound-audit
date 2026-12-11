"""CL602 local test: write the STAND-IN verdict file the judge reads in the local test, from the 'fixture' of cases_initread_cl602.json, in the
same line format as the 11-22 rebuild's verdict_AB.txt (RECORD <tag> cpu_capability=... param_bytes_sha256=... initial_model_state_sha256=...).
It is not a measurement and never stands for the real file: the real judging passes verdict_AB.txt and its bound SHA.

usage: python -I -B make_standin_verdict_cl602.py CASES_JSON OUT"""
import hashlib, json, sys

with open(sys.argv[1], encoding='utf-8') as f:
    fx = json.load(f)['fixture']
params = {k: hashlib.sha256(v.encode()).hexdigest() for k, v in fx['params'].items()}
p = hashlib.sha256(json.dumps(params, sort_keys=True).encode()).hexdigest()
s = hashlib.sha256(fx['state_bytes'].encode()).hexdigest()
rows = ['# CL602 local test: STAND-IN for checks/20261122_cl526/records/rebuild_01/verdict_AB.txt, made from the test fixture; not a measurement.']
for tag in ('seed2', 'mx_v2', 'my'):
    rows.append('RECORD %s cpu_capability=STANDIN torch=standin num_threads=1 mkl=False param_bytes_sha256=%s initial_model_state_sha256=%s '
                'torch_state_after_model=%s' % (tag, p, s, '0' * 64))
rows.append('RESULT STANDIN part=AB')
data = ('\n'.join(rows) + '\n').encode('ascii')
with open(sys.argv[2], 'xb') as f:
    f.write(data)
print('STANDIN_VERDICT %s param_bytes_sha256=%s initial_model_state_sha256=%s sha256=%s' % (sys.argv[2], p, s, hashlib.sha256(data).hexdigest()))
