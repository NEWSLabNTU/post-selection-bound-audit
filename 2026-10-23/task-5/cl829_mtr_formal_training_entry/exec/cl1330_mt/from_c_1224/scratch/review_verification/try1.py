import sys,json,hashlib,types,os,importlib
from pathlib import Path
sys.dont_write_bytecode=True
T=Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\tail08')
sha=lambda b:hashlib.sha256(b).hexdigest()
enc=lambda x:(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def load(p,name):
    m=types.ModuleType(name);m.__file__=str(p);exec(compile(p.read_bytes(),str(p),'exec'),m.__dict__);return m
w=load(T/'b08_r2/wire08b.py','w08b')
print('L of 08B exists',(w.L/'contact08.py').exists(),type(w.listing()))
impl=sha(w.listing());r,v,q=b'r\n',b'v\n',b'q\n'
t=enc(dict(attempt='08B',verdict='PASS',implementation=impl,ruling=sha(r),independent_review=sha(v),request=sha(q),classified='not a digest'))
print('08B bad ticket accepted, dispatch bytes',len(w.packet(impl,t,sha(t),r,v,q)))
for s in ('08','07'):
    P=T/('ocert'+s+'_r3');c=load(P/'wire.py','wire'+s);print(s,'L',c.L,(c.L/'contact08.py').exists())
    try:c.send('x',b'')
    except Exception as e:print(s,'send ->',type(e).__name__,str(e)[:160])
    pkg=sha((P/'FILES').read_bytes());g=dict(attempt='ORDERCERT139_'+s,seed=s,verdict='PASS',package=pkg,from_ns=1797784341835774059,until_ns=1798473540000000000,k6_active=False,other_ram_bytes=0,other_gpu_mib=0,ruling=sha(r),old_hold='x')
    if s=='08':g.update(supplement='x',authorty='x',delegated='99b858a540cd844dd75b61ed31eb9501efb3dea8036fb4dbfef15e3db3746562')
    else:g.update(s08_expected=True)
    raw=enc(g);sys.modules.pop('install',None);n=len(sys.path)
    print(s,'bad grant accepted, bytes',len(c.packet(pkg,raw,sha(raw),r)));sys.path[:]=sys.path[len(sys.path)-n:]
print('exists any pycache made',[str(p) for p in (T/'ocert08_r3/__pycache__',T/'ocert07_r3/__pycache__',T/'b08_r2/__pycache__') if p.exists()])
# share.rule on stand-in folders
import tempfile
H=Path(tempfile.mkdtemp(dir=Path(__file__).parent))
sup=types.ModuleType('supervisor')
def need(ok):
    if not ok:raise ValueError
sup.need=need;sup.read=lambda p,pin=None:p.read_bytes();sup.HOME=H;sup.dest=lambda s:H/('MT_CL1330_ORDER_CERT_'+s);sys.modules['supervisor']=sup
sh=load(T/'ocert07_r3/share.py','share')
print('(a)',sh.rule('07',dict(s08_expected=True)))
(H/'MT_CL1330_08B').mkdir();(H/'MT_CL1330_08B/EXIT').write_bytes(b'0\n')
print('(b)',sh.rule('07',dict(s08_expected=True)))
(H/'MT_CL1330_ORDER_CERT_08_code').mkdir()
print('(c)',sh.rule('07',dict(s08_expected=True)),'expected False:',sh.rule('07',dict(s08_expected=False)))
# capacity of the synthetic small host
shape=lambda k:(32,4) if k==0 else (32,1) if k<6 else (2+k%6,0)
AN=sum(1+(nv-1)*(1+L) for nv,L in map(shape,range(32)));print('small actions',AN,'needed',2*(AN*17113+32*60)+55_000_000_000)
