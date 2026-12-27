"""Offline only. Verify the named public-code commitments and administrative receipts. No station data."""
from pathlib import Path
import hashlib, json, math
T=Path(__file__).resolve().parents[1]
OP=Path(__file__).resolve().parent
U="MT07NU118_20261222_A01"
C=T/"cl1330_keyan10/mt/nuplan07_case"
X=T/"cl829_mtr_formal_training_entry/exec"
D=X/"eval_4090_118_20261212/records"
def h(x):return hashlib.sha256(x).hexdigest()
def canon(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode()
def checked(x,s):
    b=x.read_bytes()
    if h(b)!=s:raise ValueError(x.name)
    return b
def lines(k,hx):
    return checked(D/f"mt07_{U}_{k}.txt",hx).decode("utf-8-sig").splitlines()
a=lines("S004","bd8d963a2160b3aae7eac31cc365e72ad622963c7e03a613c255a132abeaeb43")
b=lines("S005","767ea1a5041dd7500ac83a8d732f0e13be0b5d6eaa53e3ab27e47c38a2454bc0")
d=lines("DIAG_K7_01","6f5ec7117a90db0ba6ef59151d4c05d5a542d0d5e9bd872fc0182f380c399ec0")
assert a[-2]==d[-2]=='SSH_EXIT 0' and b[-2]=='SSH_EXIT 1'
assert "RuntimeError: comparison hold" in b
for log in [a,b,d]:
    p=Path(log[1].split(" ",1)[1])
    assert p.resolve().is_relative_to(T)
    assert h(p.read_bytes())==log[2].split()[-1]
s,z,r=[json.loads(log[4]) for log in [a,b,d]]
assert s['ticket']==z['ticket'] and s['ticket']['number']==U
assert h((OP/'MTR07_DEV_CHECK_A01_r2.md').read_bytes())==s['ticket']['grant']
assert h((C/'CASE07.pyz').read_bytes())==s['ticket']['case']
assert s['slot']=='7' and s['exit']==0 and z['slot']=='K7' and z['exit']==0
e,=z['evidence']
assert e['program_sha256']==h((X/'eval_4090_production_20261212/tools/compare_ledgers.py').read_bytes())
assert e['file_sha256']==r['sha256'] and r['pair']=='K7' and r['comparable'] is True
sums=r['comparisons']; assert len(sums)==3
assert h(canon(dict({k:r[k] for k in ['pair','comparable','ledger','strict']},comparison_tags=sorted(sums))))==e['projection_sha256']
adapter=X/'label_free_throughput_20261206/nuplan/derived/mtr_adapter_tp.py'
cfg=json.loads((C/'CASE.json').read_bytes())
assert [v for k,v in cfg["preinstalled"].items() if k.endswith("/throughput/mtr_adapter_tp.py")]==[h(adapter.read_bytes())]
print("administrative receipts bound; originals success, comparison HOLD, diagnostic success; strict =",r['strict'])
p=sums['alone_vs_first_in_natural_batch']; q=sums['alone_vs_last_in_batch']; z=sums['first_vs_last_in_batch']
n=r['windows']
assert n==2915 and all(x['actions']==n for x in [p,q,z]) and p==q
assert z['max_xy_gap_m']==0 and z['bitwise_equal_actions']==n and set(z['per_field_equal'].values())=={n}
assert all(x['per_field_equal']['kept_ids']==n and x['top1_changes']==x['kept_set_changes']==0 for x in [p,q,z])
print("batch first vs last numerically equal per == in every field",n,"not a byte-identity claim")
print("single vs batch unique windows",n,"above_0.1mm",p['above_0.1mm'],"above_1mm",p['above_1mm'],"max_mm",1000*p['max_xy_gap_m'])
print("changes of top1, ordered kept ids, kept set",p['top1_changes'],n-p['per_field_equal']['kept_ids'],p['kept_set_changes'])
cap=math.sqrt(2)*1000*p['max_abs']['kept_traj']
assert cap<0.1 and p['max_xy_gap_m']>0.001
print("kept coordinate max mm",1000*p['max_abs']['kept_traj'],"xy Euclidean bound mm",cap)
print("strict exceedances 0.1mm or 1mm outside kept six. No error score, no causal diagnosis, no pass.")
print("max_abs_delta_probability",p["max_abs"]["probs"])
