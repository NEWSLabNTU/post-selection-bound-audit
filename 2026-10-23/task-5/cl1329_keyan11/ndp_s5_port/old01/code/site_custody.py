"""NDPNet E9 only. Exact package inventory and a single write-only restricted sink."""
import dataclasses,hashlib,json,os,stat,sys
from pathlib import Path,PurePosixPath

ENTRY='tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
SOURCE='3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36'
BUCKET='3a01e7adbecc5a8c753ace14512959ac2c7e3961b17031257979bc794f69befe'
SEEDS=(20261006,20261007,20261008)
def need(v):
    if not v:raise ValueError('S5 sealed domain')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def pack(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode()
def unique(items):
    out=dict(items)
    need(len(out)==len(items))
    return out
def parse(raw):return json.loads(raw,object_pairs_hook=unique)
def token(v):
    need(type(v) is str and len(v)==64 and all(x in '0123456789abcdef' for x in v))
    return v
def checked(p,h):
    need(p.resolve(strict=True)==p and p.is_file())
    raw=p.read_bytes()
    need(sha(raw)==token(h))
    return raw

def inventory(code,pin,pins):
    manifest=code/'FILES.json'
    m=parse(checked(manifest,pin))
    need(isinstance(m,dict) and 'FILES.json' not in m)
    seen=set()
    for p in code.rglob('*'):
        need(not p.is_symlink())
        if p.is_dir():continue
        need(p.is_file())
        seen.add(p.relative_to(code).as_posix())
    need(seen==set(m)|{'FILES.json'})
    for k,h in m.items():
        q=PurePosixPath(k)
        need(not q.is_absolute() and '..' not in q.parts and k==q.as_posix() and '\\' not in k)
        checked(code/k,h)
    need(tuple(pins)==(m['first_bucket.py'],BUCKET,m['retained107/FILES.sha256']))
    need(m['s5_buckets_pc.py']==BUCKET and m['s5_source_pins.json']==SOURCE)
    need({'parent.py','bridge.py','lane.py','admission.py','site_entry.py','site_resources.py',
          'site_custody.py','code.json','source5.py','s5_timing.py','k6_projection_r2.py',
          'k6_directed_pc.py',ENTRY+'/main.py',ENTRY+'/adapter_r3.py',ENTRY+'/fixed_history_pc.py',
          ENTRY+'/train_refs.json','retained107/GROUPS_CL1318.tsv'}<=set(m))
    need(not set(m).intersection({'host5.py','prior_a01.py','grant.json','OWNER_S5_A02.txt'}))
    reader={}
    for line in (code/'retained107/FILES.sha256').read_text(encoding='utf8').splitlines():
        h,name=line.split('  ',1)
        k='retained107/'+name
        need(k not in reader and h==m[k])
        reader[k]=h
    need(set(reader)=={k for k in m if k.startswith('retained107/') and k!='retained107/FILES.sha256'})
    return m

def inputs(source):
    need(sha(source)==SOURCE)
    data=parse(source)
    path=Path(data['derived_241'])
    paths=[path/'LANDED_CL1169.json']+[Path(data['support'][k]) for k in ('native','cache','features')]
    for s in SEEDS:
        b=data['ledgers'][str(s)]
        paths.extend([path/b['manifest'],path/('ndpnet_'+str(s)+'.bin')])
    need(len(set(paths))==10)
    return tuple(paths)

def coded(x):
    # Tagged pairs preserve tuple/group keys, sets, scalar values and Response records.
    if dataclasses.is_dataclass(x):
        need(type(x).__name__=='Response')
        return {'@response':coded(dataclasses.asdict(x))}
    if isinstance(x,dict):
        if all(type(k) is str and not k.startswith('@') for k in x):
            return {k:coded(v) for k,v in x.items()}
        return {'@pairs':[[coded(k),coded(v)] for k,v in x.items()]}
    if isinstance(x,(tuple,set,frozenset)):
        return {'@'+type(x).__name__:[coded(v) for v in (x if isinstance(x,tuple) else sorted(x))]}
    if isinstance(x,list):return [coded(v) for v in x]
    if type(x).__module__.split('.')[0]=='numpy':
        need(getattr(x,'ndim',1)==0)
        return coded(x.item())
    need(x is None or type(x) in (float,int,str,bool))
    return x

def verify_output(rows,summary,proof,plan):
    need(len(rows)==107 and tuple(rows)==tuple(plan) and tuple(summary['table_checks'])==tuple(plan))
    need(summary['scope']=='E9' and summary['training']=='pending_control')
    need(summary['release'] is False and summary['zero_proven'] is False)
    need(proof.faults() and proof.cv_both() and proof.finished)
    need(summary['faults_by_seed']==proof.by_seed and summary['joint_faults']==proof.detected)
    need(summary['directed_endpoints']==proof.endpoints and set(proof.endpoints)=={'joint','seed only'})
    need(tuple(proof.events)==summary['fault_events'] and len(proof.events)==24)
    single={'physical','fold','views','sign','arms','native','draw'}
    joint={'pool','failed','report'}
    need(set(proof.by_seed)==set(SEEDS) and all(v==single for v in proof.by_seed.values()))
    need(proof.detected==joint)
    events=set()
    for g,owner,name,good,bad,module,line in proof.events:
        need(g==(0,'P2',4,0) and good=='control_accepted' and bad=='mutation_rejected')
        need(type(module) is str and module and type(line) is int and line>0)
        events.add((owner,name))
    need(events=={(s,k) for s in SEEDS for k in single}|{('joint',k) for k in joint})
    for label,members in (('seed only',SEEDS[:1]),('joint',SEEDS[:2])):
        z=proof.endpoints[label]
        need(z['passing']==members and z['rows']==8*(len(members)+int(len(members)>=2)))
        need(z['W2_fault'] in ('rejected','not_separated'))
    for g,r in rows.items():
        need(set(r)=={'table_check','cells','choices','passing','moves','retained','eligible','matched_joint','views'})
        c=r['table_check']
        need(c==summary['table_checks'][g] and c['primary']['group']==g)
        good=r['passing']
        need(good==summary['eligibility'][g]==c['primary']['passing'])
        need(c['primary']['scope']=='E9' and c['primary']['training']=='pending_control')
        need(c['primary']['primary_rows']==8*(len(good)+int(len(good)>=2)))
        # Preserve any supplemental failure/incompleteness verbatim without gating on it.
    need(summary['joint_support']==(len({r['passing'] for r in rows.values()})==1 and len(good)>=2))
    need({'diagnostics','eligibility','amplitudes','proof','moves'}<=set(summary))

def exclusive(p):
    need(p.parent.resolve(strict=True)==p.parent)
    fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0),0o600)
    f=os.fdopen(fd,'wb')
    if os.name=='posix':
        d=os.open(p.parent,os.O_DIRECTORY)
        try:os.fsync(d)
        finally:os.close(d)
    return f

class Sink:
    def __init__(self,file,context,attempt,package):
        self.file=exclusive(file)
        self.header=dict(schema='S5-restricted-1',context=context,attempt=attempt,package=package,
                         scope='E9',training='pending_control',T1=False,V=False)
    def receive(self,rows,summary,proof,plan):
        need(not self.file.closed and self.file.tell()==0)
        verify_output(rows,summary,proof,plan)
        raw=pack(dict(self.header,rows=coded(rows),summary=coded(summary)))+b'\n'
        with self.file as f:
            need(f.write(raw)==len(raw))
            f.flush()
            os.fsync(f.fileno())
        return sha(raw)
