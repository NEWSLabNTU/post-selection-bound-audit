"""Review only: builds the three texts offline from the delivered files and writes them into this folder. No transport is loaded."""
import sys,json,hashlib,importlib.util
from pathlib import Path
sys.dont_write_bytecode=True
S=Path(__file__).resolve().parent
T=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/tail08')
sha=lambda b:hashlib.sha256(b).hexdigest()
enc=lambda x:(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def load(p,name):
    s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
w=load(T/'b08_r2/wire08b.py','wire08b')
names=w.listing();print('08B listing',sha(names))
r,v,q=b'ruling\n',b'review\n',b'request\n'
def put(n,b):(S/n).write_bytes(b);print(n,len(b),'CR' if b'\r' in b else 'no CR',max(map(len,b.split(b'\n'))))
# a ticket that lacks what the server asks for: scope, run, original, classified
bad=enc(dict(attempt='08B',verdict='PASS',implementation=sha(names),ruling=sha(r),independent_review=sha(v),request=sha(q)))
put('b08.sh',w.packet(sha(names),bad,sha(bad),r,v,q))
put('classify.sh',w.ask((T/'b08_r2/classify08.py').read_bytes()))
put('collect08b.sh',w.ask((T/'b08_r2/receive08b.py').read_bytes(),'0'*64,'1'*64))
R=b'ruling text\n'
for s,extra in (('08',dict(delegated='99b858a540cd844dd75b61ed31eb9501efb3dea8036fb4dbfef15e3db3746562',old_hold='x',supplement='x',WRONG='x')),('07',dict(old_hold='x',s08_expected=True))):
    for n in ('install',):sys.modules.pop(n,None)
    sys.path[:]=[p for p in sys.path if 'ocert' not in p]
    D=T/f'ocert{s}_r3';m=load(D/'wire.py','wire'+s)
    print(s,'transport file expected at',m.L/'contact08.py','exists',(m.L/'contact08.py').exists())
    g=dict(attempt='ORDERCERT139_'+s,seed=s,verdict='PASS',package=sha((D/'FILES').read_bytes()),from_ns=1797784341835774059,until_ns=1798473540000000000,k6_active=False,other_ram_bytes=0,other_gpu_mib=0,ruling=sha(R),**extra)
    raw=enc(g)
    try:put(f'cert{s}.sh',m.packet(g['package'],raw,sha(raw),R))
    except Exception as e:print(s,type(e).__name__,e)
print('08B transport file',w.L/'contact08.py',(w.L/'contact08.py').exists())
