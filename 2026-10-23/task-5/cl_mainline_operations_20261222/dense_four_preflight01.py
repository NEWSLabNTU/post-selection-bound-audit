"""Local consistency review only. No SSH, station, or attempt. No primary content."""
import ast,hashlib,json,os,re,sys,types
from pathlib import Path
from datetime import datetime
assert __debug__ and sys.flags.isolated and sys.dont_write_bytecode
M=Path(__file__).resolve().parent
T=M.parent
D=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/four_pc01'
A=T/'cl1330_keyan10/t1'
J=D.parent/'join30/event30'
def sha(b):return hashlib.sha256(b).hexdigest()
def pinned(p,h):
    b=p.read_bytes()
    assert sha(b)==h, p.name
    return b
def serial(o):return json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def module(k):
    assert k not in sys.modules
    m=types.ModuleType(k)
    m.__file__=str(D/(k+'.py'))
    sys.modules[k]=m
    exec(compile(src[k+'.py'],m.__file__,'exec'),m.__dict__)
    return m
p=pinned(D/'PINS.txt','d2d257f184170a2d238ebd600144e24326f689af9e94a7defb73c514b9e5c73b')
idx=[r.split('  ') for r in p.decode('ascii').splitlines()]
assert len(idx)==6 and [a[1] for a in idx]==['four.py','receive.py','validate.py','synthetic.py','synthetic.txt','INTERFACE.md']
src={nm:pinned(D/nm,h) for h,nm in idx}
f=module('four')
pc=module('receive')
v=module('validate')
assert not os.path.lexists(pc.EVENT)
for nm,h in [('OWNER_DENSE_FOUR_20261222.json',pc.OWNER),('DENSE_SUPPLEMENT_SCOPE_20261222_r3.md',pc.SCOPE),('DENSE_FOUR_AUTH_REFERENCE_20261222_r4.md',pc.REFERENCE),('CLAIMS_DENSE_FOUR_AUTH_REFERENCE_20261222_r4.txt',pc.CLAIMS)]:pinned(M/nm,h)
pinned(A/'ISSUED_T1_r4.json','327f5c1f1ea6c4043399db2e818784542d00d9d1041db8cffcc0bf131b32a57e')
pinned(pc.ORIG/'owner_only.py',pc.ACL)
pinned(pc.ORIG/'exit_log.py','8c0d826cf0f158762735bde8d95acea0ec566ab23d3fc69ff5552c157deef57e')
pinned(pc.LOG.parent/'ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
issue=json.loads(pinned(J/'issue.json',pc.J))
a=json.loads(pinned(J/'bind241.json',issue['prepared']))
assert issue['prepared']=='2f2a49224b4414c6cc1fd9097ed8426dde2299515ee7c95ca07256b35cfb31e3'
assert a['reader']==issue['reader']==f.READER and a['authorization']==issue['grant']
cfg='ac3b9dd9cece469186b69db9de65cc80fccdeea085e8baf12573ebc0e66c2226'
receipt='e88774da3ae6c1fc849016820a2c45fda588a518e9ef2bedaffefaba56c78631'
assert a['configuration']==cfg and pc.COMPLETE=='c2c3dfe78cbbbcfd688b4176fb0223dd54d1d9b726b8d737ba67823d12533fd4'
assert f.ATTEMPT=='DenseTNT-CL1330-T1-a01' and f.ID==f.ATTEMPT+'-four-r3'
assert f.ROOT=='/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1' and pc.EVENT==D.parent/f.ID
ss=['20261006','20261007','20261008']
assert len(f.ALLOWED)==8 and set(f.ALLOWED)=={'restricted/restricted_summary.json','restricted/joint.json',*['reader-journal/closed-'+s for s in ss],*['restricted/'+s+'/seed.json' for s in ss]}
raw=pinned(M/'records/DENSE_FOUR_POINTS24_01.json',pc.FP)
assert len(raw)==1939 and serial(json.loads(raw))==raw
assert set(json.loads(raw))=={s+'.'+k for s in ss+['joint'] for k in ('C_eval','N6','S','W1','W2','W4')}
ideal=sha(serial([f.ID,pc.OWNER,pc.SCOPE,pc.REFERENCE,pc.CLAIMS,pc.J,pc.COMPLETE,receipt,f.READER,cfg,sha(raw),sha(src['four.py']),sha(src['validate.py'])]))
script,b=pc.render(f,src['four.py'],raw,sha(raw),cfg,receipt)
assert b==ideal=='7dbcdbb0322a94b46c9af4513cc1df42d2877030d7ba52d6df7a7ac9499c24a1'
assert len(script)==15612 and sha(script)=='cc10ff274612c00b8a5936e681147ea06b4f47c3d924fa6d1d4e13614ca59dea'
head=b"set -eu\numask 077\nulimit -c 0\n/usr/bin/python3 -IB - <<'PY'\n"
assert script.startswith(head+src['four.py']+b"\nraise SystemExit(run(") and script.endswith(b'\nPY\n')
tree=ast.parse(script[len(head):-3])
call=tree.body[-1].exc.args[0]
assert call.func.id=='run' and [ast.literal_eval(x) for x in call.args]==[raw,pc.FP,cfg,b]
print("stage",f.ID,"custodian_receipt_sha",receipt,"configuration",cfg)
print("order bytes",len(script),"request",sha(script),"binding",b)
fx=module('synthetic')
fx.checks()
g=fx.verify(fx.BLOBS)
assert v.accepted(g) and fx.CANARY.encode() not in serial(g)
assert not os.path.lexists(pc.EVENT)
print("synthetic only",len(g['arms']),'sets of',len(g['arms']['joint']),'arms,',len(g['transfer']['directions']),'directions,',len(g['transfer']['T']),'targets. No receiver or station invoked.')
print('PASS independent render / eight source names / no claim',datetime.now().astimezone().isoformat())
