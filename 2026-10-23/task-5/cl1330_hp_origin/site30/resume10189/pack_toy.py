"""Build an isolated transient administrative fixture with no protected input sources."""
import ast,zlib,base64,hashlib,json,re,sys
from pathlib import Path
D=Path(__file__).resolve().parent
Q=D.parents[1]
T=Q.parent
K=T/'cl1330_keyan10/q6'
R=Q/'pc30_r2'
B=Q/'ac2'
S=D.parent
H=lambda b:hashlib.sha256(b).hexdigest()
def r(p,h=None):
    x=p.read_bytes()
    if h:assert H(x)==h
    return x.decode()
def replace(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b)
def section(s,x,y,v):
    a=s.index(x);b=s.index(y,a)
    return s[:a]+v+s[b:]
def methods(p,names):
    src=r(p)
    rows=[ast.get_source_segment(src,k) for k in ast.parse(src).body if getattr(k,'name',None) in names]
    assert len(rows)==len(names)
    return '\n'.join(rows)+'\n'
ac={k+'.py':r(B/(k+'.py')) for k in ('site_bootstrap','accounting_service','wire30','site_entry','q6','isolation','ho_evidence')}
ac['site_bootstrap.py']=replace(ac['site_bootstrap.py'],'        finally:os._exit','        except BaseException:\n            import traceback;traceback.print_exc()\n        finally:os._exit')
raw=r(B/'ho_reader.py')
ac['ho_reader.py']="import re\nfrom pathlib import Path\n"+raw[raw.index("PURPOSE_HELDOUT ="):raw.index("HEX64 =")]+raw[raw.index('class AccessLog:'):raw.index('    def _entries(self):')]
ac['ho_common.py']='import os,time,hashlib,json,math,ctypes,resource\nimport numpy as np\n'+methods(B/'ho_common.py',('Refused','need','now','sha_bytes','plain','put','put_json','append_line','harden'))
ac['ho_label.py']=r(D/'toy_label.py')+'\n'+methods(B/'ho_label.py',('registered_reader','prepared_log'))
ac['config30.py']="""import hashlib
ORIGINAL=hashlib.sha256(b'{"fixture":true}').hexdigest()
PRE='e'*64
def rebind(raw,pins,branch):
    assert hashlib.sha256(raw).hexdigest()==ORIGINAL and branch=='A'
    return dict(fixture=True,branch=branch)
"""
for i in range(27-len(ac)):ac['empty%d.py'%i]=''
pkg={n+'.py':r(R/'site/custody30'/(n+'.py')) for n in ('__init__','channel','base','verify')}
pkg['local30.py']='class Local:\n    def __init__(self,t):self.t=t\n    def verified_inputs(self,b):return iter(()),None,{}\n'
outer={n+'.py':r(R/(n+'.py')) for n in ('ordinary30','desk_link','exchange30','relay30')}
outer['station_resume30.py']=r(D/'station_resume30.py')
outer['ordinary_site.py']=r(S/'ordinary_site.py')
ob=r(S/'observer30.py').replace('from dispatch30 import','from dispatch_resume30 import')
ob=section(ob,'def gpu(query):','def event_time():',r"""def snapshot():
    return (('sample '+stamp()+'\n'+'gpu0 free_mib=0 used_mib=0\nprocesses: none, reading ok\ndisk /synthetic 0\ndisk /fixture 0\nram_available_kb 0\n').encode(),0,0,[])
def gate(p):
    need(datetime.datetime.now().astimezone()<datetime.datetime.fromisoformat(p['valid_until']))
    return snapshot()[0],b'gates passed synthetic only\n'

""")
outer['observer30.py']=ob
x=r(D/'dispatch_resume30.py','81b8916dba3df2b9d6d38c95afb1aab7ba26448738294ac29a618fc86a439c10')
x=section(x,'def roots(cfg):','def stamp():','def roots(cfg):return []\ndef readonly(cfg):return []\n')
x=x.replace('len(paths)==12','len(paths)==0')
x=replace(x,'        trace=ex.__traceback__','        import traceback;traceback.print_exc()\n        trace=ex.__traceback__')
pc={n+'.py':r(K/(n+'.py')) for n in ('pc_register30','receiver30_r2','supervisor30','resume_exchange')}
assert H(pc['resume_exchange.py'].encode())=='f88cb2c015dc0aac982c895c8542a7b5a1af357876ae70d11413ddcb4c623303'
for n in ('resume_exchange.py','supervisor30.py'):
    pc[n]=re.sub(r'^from cryptography\..*? import ', 'from toy_sign import ',pc[n],flags=re.M)
pc['toy_sign.py']=r(D/'toy_sign.py')
for g in (pc,outer,ac,pkg):
    for n,src in g.items():ast.parse(src,feature_version=(3,10))
ast.parse(x,feature_version=(3,10))
schema=r(K/'test30_r2.py').split("db.executescript('''")[1].split("'''")[0]
d=dict(ac=ac,pkg=pkg,outer=outer,dispatcher=x,pc=pc,auth=r(K/'authority30.py'),schema=schema)
data=json.dumps(d,separators=(',',':'),sort_keys=True).encode()
src=r(D/'toy_run.py').replace('__CONTENTS__',base64.b64encode(zlib.compress(data,9)).decode())
ast.parse(src,feature_version=(3,10))
body="set -eu\numask 077\ncd /tmp\nenv -i HOME=/tmp PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES='' /usr/bin/python3 -IBS - <<'PY'\n"+src+"\nPY\n"
policy=r(T/'cl131_post_seed2_tools/phase_b/ssh_log.py')
pat=[ast.literal_eval(n.value.args[0]) for n in ast.parse(policy).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('DENY','RM')]
assert len(pat)==2 and all(not re.search(p,body) for p in pat)
for n,b in [('source.json',data),('synthetic.sh',body.encode())]:
    p=D/sys.argv[1]/n
    p.parent.mkdir(exist_ok=True)
    with p.open('xb') as f:f.write(b)
    print(n,H(b),len(b))
