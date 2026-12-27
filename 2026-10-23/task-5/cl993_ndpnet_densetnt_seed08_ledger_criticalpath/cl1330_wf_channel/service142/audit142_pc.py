"""Local source/receipt check only. No service import, key, offer or connection."""
import ast
import hashlib
import json
from pathlib import Path


def require(ok):
    if not ok:
        raise ValueError('142 source or receipt mismatch')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def checked(path, pin):
    data = path.read_bytes()
    require(digest(data) == pin)
    return data


here = Path(__file__).resolve().parent
wf = here.parent
t5 = wf.parents[1]
source = t5 / 'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/mig142_pc_r1'
logs = t5 / 'cl471_wayformer_training/remote/ssh142_log'
issue = t5 / 'cl1330_keyan10/wf/approval22/issue13_r3'


def receipt(n, script, pin):
    folder = logs / f'{n}_10.2.15.142'
    raw = (folder / 'meta.json').read_bytes()
    if n == 3264:
        require(digest(raw) == 'fe9095dd00a54000f7f423fa401d51d5489e048bce1f7678f4d1c03ba2cdca31')
    meta = json.loads(raw)
    require(meta['host'] == '10.2.15.142' and meta['rc'] == 0 and meta['n'] == n)
    require(meta['stdout_sha256'] == pin)
    checked(source / script, meta['request_sha256'])
    return checked(folder / 'stdout.txt', pin).decode().splitlines()


venv = receipt(3263, 'admin13_142_missing02.sh', 'a2371c6536def745cf2267deb98cfa298a273f8803a6f37a56b77bcb7e1c7833')
system = receipt(3264, 'transport_sys142_01.sh', '58f5af3991a36f10e0dafde5aa8435c0126ea78b4a11e7f0278669e3261c804d')
raw = (here / 'dependencies142.py').read_bytes()
tree = ast.parse(raw, feature_version=(3, 10))
constants = {t.targets[0].id: ast.literal_eval(t.value) for t in tree.body
             if isinstance(t, ast.Assign) and not isinstance(t.value, ast.Call)}
expected = {}
for line in system:
    parts = line.split()
    if len(parts) == 4 and parts[1].startswith('/usr/lib/python3/dist-packages/'):
        key, path, actual, sha = parts
        require(path == actual and key not in expected)
        expected[key] = (path.removeprefix('/usr/lib/python3/dist-packages/'), sha)
require(len(expected) == 11 and constants['PINS'] == expected)
py = '/home/thsxw/cl464/venv310/bin/python'
require(constants['PY_SHA'] + '  ' + py in venv)
require('python 3.10.12 ' + py + ' ' + constants['ABI'] in venv)
require('interpreter /usr/bin/python3.10 /usr/bin/python3.10 ' + constants['PY_SHA'] in system)
require('version numpy 2.2.6' in venv and 'OpenSSL OpenSSL 3.0.2 15 Mar 2022' in system)
roles = json.loads(checked(issue / 'ROLES13.json', 'edfdf4d57bc13a4468c6de0355e66ac055934dbea63f716f94a5462fb1e21d58'))
for name in ('channel30', 'endpoint142', 'relay30', 'port30_142', 'attach142', 'prior30'):
    folder = source / 'site142_r2' if name in ('port30_142', 'attach142') else wf / 'r2'
    code = checked(folder / (name + '.py'), roles['selected']['142/transport-or-forward/' + name + '.py'])
    if name == 'relay30':
        stages, = [ast.literal_eval(t.value) for t in ast.parse(code).body
                   if isinstance(t, ast.Assign) and getattr(t.targets[0], 'id', '') == 'STAGES']
        require(constants['PHASES'] == {s: 'receive_history' if s == 'project' else 'send_' + s for s in stages})
ends = checked(wf / 'pc13/ends13.py', 'b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6')
def params(module):
    f, = [t for t in module.body if isinstance(t, ast.FunctionDef) and t.name == 'enter142']
    return [a.arg for a in f.args.args]
require(params(ast.parse(ends)) == ['endpoint142'] + params(tree))
print('PC static only: 2 receipts, 11/11 dependency pins, 6 role pins, 4 phases, ends13 signature')
print('dependencies142.py', digest(raw))
