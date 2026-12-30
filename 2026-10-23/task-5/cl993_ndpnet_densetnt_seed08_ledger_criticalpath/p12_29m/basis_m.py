"""29M offline: named ordinary software and administrative sources only."""
import ast
import hashlib
import importlib.util
import json
from pathlib import Path

T = Path(__file__).resolve().parents[2]
ROOT = T / "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree"


def check(k, got, expected):
    print(k, 'observed=', got, 'expected=', expected, flush=True)
    if got != expected:
        raise ValueError(k)


items = json.loads(Path(__file__).with_name("basis_m.json").read_bytes())
# Adjacent receipt, filled draft, then remaining sources, in that order.
raw = {}
for i in (2, 1, *range(3, len(items)+1)):
    rel, digest = items[i-1]
    body = (T / rel).read_bytes()
    check(f'source-{i:02d} '+Path(rel).name, hashlib.sha256(body).hexdigest(), digest)
    if i <= 35:
        raw[i] = body
    if i == 2:
        lines = body.decode('utf-8-sig').splitlines()
        check('step0-tail',lines[-1],'RESULT: PASS')
        check('step0-filled',lines[1],'draft sha256 after fill: '+items[0][1])
claims = raw[1].decode('utf-8-sig')
for i in (3,4,5,6,7,8,9,10,11,12,13):
    check('dispatch-ref-'+str(i),items[i-1][1] in claims,True)
check('29A-side',raw[7].decode('utf-8-sig').splitlines()[-1], 'RESULT: PASS')
check('29A-pair',items[5][1] in raw[7].decode('utf-8-sig'), True)
inv = json.loads(raw[14])
for i in range(16,24):
    k=(T/items[i-1][0]).relative_to(ROOT).as_posix()
    check('T1-listed '+Path(k).name,inv[k],items[i-1][1])
for i in (17,18):
    for j in (23,25):
        check('pinned-reader-'+str(i)+'-'+str(j),items[i-1][1].encode() in raw[j],True)
def body(i,fn):
    return ast.dump(next(n for n in ast.parse(raw[i]).body if isinstance(n,ast.FunctionDef) and n.name==fn))
for name in ('features','menu','prepare_scene','finite'):
    check('same-function-'+name, body(18,name)==body(19,name), True)
check('same-function-physical',body(18,'physical')==body(20,'physical'),True)
for module in ('numpy','psutil'):
    print('local preinstalled',module,'observed=',importlib.util.find_spec(module) is not None,'expected=inventory only')
print('SCOPE PASS ordinary sources only, no launch')
