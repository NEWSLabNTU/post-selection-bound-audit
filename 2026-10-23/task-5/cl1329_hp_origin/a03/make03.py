"""PC-only construction, never loads a candidate module or issues a run."""
import ast,hashlib,difflib,json,zipfile,io,re
from pathlib import Path
D=Path(__file__).resolve().parent
A=D.parent/'a02'
T=A.parent.parent
H=lambda b:hashlib.sha256(b).hexdigest()
def put(n,b):
 with (D/n).open('xb') as f:f.write(b)
 print(n,len(b),H(b))
def dump(o):return (json.dumps(o,indent=2)+'\n').encode()
def readzip(b):
 with zipfile.ZipFile(io.BytesIO(b)) as z:
  assert len(set(z.namelist()))==len(z.namelist())
  return {k:z.read(k) for k in z.namelist()}
def pack(m):
 b=io.BytesIO()
 with zipfile.ZipFile(b,'w') as z:
  for n,raw in sorted(m.items()):z.writestr(zipfile.ZipInfo(n),raw)
 return b.getvalue()
def edit(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
def change(b):
 return b.replace(b'HP07-a02',b'HP07-a03').replace(b'pair1303_a02',b'pair1303_a03')
def remap(b,m):
 for k,v in m.items():b=b.replace(k.encode(),v.encode())
 return b
def prior(n):
 p=T/'cl131_post_seed2_tools/phase_b/ssh_log'/('%d_10.4.42.241'%n)
 m=json.loads((p/'meta.json').read_bytes())
 b=(p/'stdout.txt').read_bytes()
 assert H(b)==m['stdout_sha256'] and m['rc']==0
 return b
b=(A/'bound24_r2.zip').read_bytes()
assert H(b)=='f7ec26220805edc514cfed96fe5c11e042a7d7b7c6d1472700921c315107e202'
z=readzip(b)
B='cl1312_hp_origin/code_only.zip'
F='cl1312_hp_origin/files.json'
O='cl1312_hp_origin/origin_outer.py'
v=readzip(z[B])
u={k:change(x) for k,x in v.items() if k!='files.json'}
assert len(z)==22 and len(u)==51
W='cl1307_keyan10/hp/workers.py'
C='cl1307_keyan10/hp/controller.py'
s=u[W].decode()
s=edit(s,'        pid,status=os.waitpid(self.pid,0)','        pid,status=self.site.wait_record(self.seed,self.pid,"terminal")')
s=edit(s,'            except BaseException:os._exit(81)',"""            except BaseException as exc:
                try:self.fault_location(exc,seed)
                finally:os._exit(81)""")
s=edit(s,'        except BaseException:\n            try:os.kill(pid,signal.SIGKILL)',"""        except BaseException as exc:
            self.fault_location(exc)
            try:os.kill(pid,signal.SIGKILL)""")
s=edit(s,'os.waitpid(pid,0);raise','self.wait_record(seed,pid,"setup-cleanup");raise')
s=edit(s,'os.waitpid(t.pid,0);t.reaped=True','self.wait_record(t.seed,t.pid,"stop-cleanup");t.reaped=True')
s+="""

    def wait_record(self,seed,pid,phase):
        # Original wait exactly once. Cleanup may observe natural exit or signal.
        child,status=os.waitpid(pid,0)
        at=time.monotonic_ns()
        try:
            slot=SEEDS.index(seed)+1
            put(self.fd,'child%d.wait'%slot,wire([phase,child,status,at]))
        except BaseException:
            if phase=='terminal':
                self.tasks[seed].reaped=True
                raise
        return child,status

    def fault_location(self,exc,seed=None):
        # First observation per process. Compare monotonic timestamps within this boot.
        try:
            at=time.monotonic_ns()
            if getattr(self,'_failure_seen',False):return
            self._failure_seen=True
            role='parent' if seed is None else 'child%d'%(SEEDS.index(seed)+1)
            category=next((k.__name__ for k in (MemoryError,TimeoutError,PermissionError,
                FileNotFoundError,ConnectionError,OSError,AssertionError,AttributeError,
                ImportError,KeyError,IndexError,TypeError,ValueError,RuntimeError,
                OverflowError,ArithmeticError) if isinstance(exc,k)),'other')
            stage='dispatch' if seed is None else 'worker'
            code='unknown'
            line=0
            units={str(self.base/k):k for k in self.files if k.endswith('.py')}
            tb=exc.__traceback__
            while tb is not None:
                c=tb.tb_frame.f_code
                if c.co_filename in units and c.co_name not in ('need','require','check'):
                    code=units[c.co_filename]
                    line=tb.tb_lineno
                    stage={'project_seed':'projection','take':'combo','start_projected_cpu':'fork',
                           'preflight_result':'cpu-receive','take_one_projection':'cpu-projection',
                           'preflight':'cpu-check','report_cpu_match_and_block':'cpu-reply',
                           'barrier':'barrier','confirm_all_three_historical_checks':'cpu-close',
                           'authorize_device_once':'device','checked_model':'model',
                           'commit_restricted_summary_only':'close'}.get(c.co_name,stage)
                tb=tb.tb_next
            put(self.fd,role+'.fault',wire([at,stage,code,line,category]))
        except BaseException:
            pass
"""
u[W]=s.encode()
u[C]=edit(u[C],b"        except BaseException:\n            self.stop();put(self.fd,'stop'",b"        except BaseException as exc:\n            self.fault_location(exc)\n            self.stop();put(self.fd,'stop'")
parent='cl1307_hp_heldout/parent_r2.py'
combo='cl1307_hp_combo/combo.py'
u[parent]=remap(u[parent],{H(v[k]):H(u[k]) for k in (combo,'cl1307_hp_combo/origin_r5.py')})
files={k:H(x) for k,x in sorted(u.items())}
u['files.json']=(json.dumps(files,indent=1)+'\n').encode()
blob=pack(u)
tree=H((json.dumps(sorted(files.items()),separators=(',',':'))+'\n').encode())
spec=json.loads(z['projection.json'])
projected=dict(MANIFEST=H(u['files.json']),TREE=tree,BUNDLE=H(blob),LINK=H(u['hp07_fd.py']),OBJECTS=spec['projected']['OBJECTS'],combo=H(u[combo]),parent=H(u[parent]))
mp={spec['projected'][k]:x for k,x in projected.items()}
plan=change(z['PLAN.tsv'])
assert plan.count(b'HP07-a03')==18
mp[H(z['PLAN.tsv'])]=H(plan)
w={k:remap(change(x),mp) if k.endswith('.py') else x for k,x in z.items()}
w[B],w[F],w['PLAN.tsv']=blob,u['files.json'],plan
rows=[]
for row in z['pins.tsv'].decode().splitlines():
 h,p=row.split('\t')
 n=p.replace('\\','/')
 assert h==H(z[n])
 rows.append(H(w[n])+'\t'+p+'\n')
w['pins.tsv']=''.join(rows).encode()
mp[H(z['pins.tsv'])]=H(w['pins.tsv'])
for k in w:
 if k.endswith('.py'):w[k]=remap(w[k],mp)
spec.update(plan=H(plan),pins=H(w['pins.tsv']),projected=projected)
for row in spec['modules'].values():row['sha256']=H(w[row['path']])
for k,row in spec['files'].items():
 n='pins.tsv' if k.endswith('pins.tsv') else k
 row['review_only']=H(w[n] if n in w else u[n])
w['projection.json']=dump(spec)
w['server_call.py']=edit(w['server_call.py'],H(z['projection.json']).encode(),H(w['projection.json']).encode())
patch=[]
for scope,old,new in [('guest',v,u),('outer',z,w)]:
 for k,x in new.items():
  if k.endswith('.py'):
   ast.parse(x,feature_version=(3,10))
   assert b'HP07-a02' not in x and b'pair1303_a02' not in x
   for key,val in old.items():
    if val!=new[key]:assert H(val).encode() not in x
  if k!=B and old[k]!=x:
   path=scope+'/'+k
   patch.extend(difflib.unified_diff(old[k].decode().splitlines(True),x.decode().splitlines(True),'a/'+path,'b/'+path))
bound=pack(w)
bindings=dict(projected,PLAN=H(plan),PINS=H(w['pins.tsv']),PROJECTION=H(w['projection.json']),BUNDLE24=H(bound),GRANT=spec['grant'],REVIEW=H(w['rhp21c.txt']),members={n:H(x) for n,x in w.items()})
lock={}
for run,number,order in [('HP07-a01',9840,'01ade0b7277152ee553cdf62048df002d7c32688a292f256003cb71e44466f3a'),('HP07-a02',9845,'732c54fdd87c58bbf8499d7cf27c78e9cc63188eaa80dab4c70e7a8e6a5e832e')]:
 x=prior(number)
 p,a=re.search(rb'verified ([0-9a-f]{64}) ([0-9a-f]{64}) ',x).groups()
 lock[run]=dict(P=p.decode(),PA=a.decode(),slot=order,receipt=H(x))
assert lock['HP07-a02']['slot'].encode() in prior(9844)
x=json.loads(prior(9852))
assert x['complete_pairs'] and x['invalid']==0 and x['counts']==dict(START=1,CONSUME=24104,OK=24104,STOP=0,CLOSED=0)
lock['HP07-a02'].update({k:x[k] for k in ('first_sha','bound_sha','exit_sha','stop_sha','journal_sha','tail_sha','counts')})
lock['HP07-a02']['classify']=json.loads(prior(9853))
prior_lock=dump(dict(run='HP07-a03',status='PC_ONLY_NOT_GRANTED',prior=lock,prior_receipts={str(n):H(prior(n)) for n in (9837,9840,9844,9845,9851,9852,9853)},order=None,approval=None))
put('bound24_r2.zip',bound)
put('bindings.json',dump(bindings))
put('bound.diff',''.join(patch).encode())
put('prior_locks.json',prior_lock)
