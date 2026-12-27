from pathlib import Path
import hashlib,runpy,numpy as np
t=Path(__file__).resolve().parents[1]
r=t/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
files=[r/(f+'.py') for f in ('integration','join22','points','strata','fullpass','wording')]
pins=[sha(p) for p in files]
print('PC generated 101-window fixture only')
for p,h in zip(files,pins):print(p.name,h)
ctx=runpy.run_path(str(files[0]))
assert pins==[sha(p) for p in files]
l=ctx['z']
print('tables',len(l['bands']['tables']),'stage output keys',sorted(l))
print('H and J computed', np.isfinite(ctx['ok'].data[20261006]['H']).sum(),np.isfinite(ctx['ok'].data[20261006]['J']).sum())
print('point keys',list(l['points']['average']))
def fail(**kw):
    raise ArithmeticError("S3_SYNTHETIC_FAULT")
obj=ctx['create'](lambda *args:None,fail)
inputs=ctx['x'].ls
def push(i):
    pred={s:v.read_predictions(v.windows[i]) for s,v in inputs.items()}
    obj.push(ctx['rows'][i]['key'],pred,np.full((30,2),i/1000.),True,mask30=np.ones(30,bool))
try:push(0)
except ArithmeticError as e:
    assert str(e)=='S3_SYNTHETIC_FAULT'
    print('uncontained_callback_error',obj.blocked,'next',obj.next)
    try:push(1)
    except ctx['wf'].adapter.day.IntegrityError:print('following_host_row_blocked=True')
    else:raise AssertionError
else:print('uncontained_callback_error=False')
print('Only tests raw callback. Host may isolate in its caller.')
