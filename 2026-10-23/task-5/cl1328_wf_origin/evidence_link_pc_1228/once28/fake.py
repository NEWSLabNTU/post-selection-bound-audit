"""No site I/O. In-memory original administrative writer shapes for candidate deltas only."""
import ast,hashlib,json,re
from pathlib import Path
d=Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def hashof(x):return sha(str(x).encode())
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def readcode(path,pin,check):
    b=path.read_bytes()
    check(path.name,pin,sha(b))
    return b
def parsejob(job,pin,check):
    data=readcode(d/(job+'_once.sh'),pin,check)
    wrapper=readcode(Path('cl131_post_seed2_tools/phase_b/ssh_log.py'),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2',check)
    # Match original wrapper expressions without importing/executing its code.
    filters={}
    for n in ast.parse(wrapper).body:
        if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('DENY','RM'):
            filters[n.targets[0].id]=re.compile(ast.literal_eval(n.value.args[0]))
    check('guard expressions',['DENY','RM'],sorted(filters))
    for k,r in filters.items():check(k,False,bool(r.search(data.decode())))
    front,b=data.split(b"<<'WF28_ONLY'\n")
    check('fixed shell lines',["nvidia-smi --help >/dev/null || exit 71",'set -eu','umask 077','ulimit -c 0',
            "export CUDA_VISIBLE_DEVICES=''","exec /usr/bin/python3 -I -B -S - "],front.decode().splitlines())
    check('trailer',True,b.endswith(b'\nWF28_ONLY\n') and b.count(b'WF28_ONLY')==1)
    src=b[:-len(b'WF28_ONLY\n')].decode()
    # Drop only the site launch guard. All pure definitions are the assembled request.
    tree=ast.parse(src)
    check('guard',True,isinstance(tree.body[-1],ast.If) and "'__main__'" in src.splitlines()[tree.body[-1].lineno-1])
    tree.body.pop()
    ns={'__name__':'wf_synthetic'}
    exec(compile(tree,'<candidate_functions>','exec'),ns)
    check('role',dict(admin='IDENTITY',summary='SUMMARY')[job],ns['MODE'])
    q={}
    exec(compile(readcode(d/'pc_receipt.py','0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728',check),'<pc>','exec'),q)
    return ns,data,q['inspect_once']

class Fake:
    def __init__(self,g,kind='',core=b'C',side=b'S'):
        self.g=g
        self.data={}
        self.seen=set()
        self.scope=g['allowed'](g['MODE'])
        self.s=g['SEEDS']
        self.root=g['R']
        self.cpu=g['CPU']
        self.r=g['RECORD']
        def put(p,**v):
            self.data[p]=wire(v)
            return sha(self.data[p])
        cpu,r=self.cpu,self.r
        prepared=put(cpu+'prepared.json',site=dict(tree=g['TREE'],at=1),issued=False,
                     archive=g['ARCHIVE'],manifest=g['MANIFEST'])
        put(cpu+'CPU.registration.json',role='CPU',prepared=prepared,handler='sample',handler_sha=hashof('handler'),
            boot='sample',argv=hashof('parent'),pid=15,starttick=23,at=2,manifest=g['MANIFEST'])
        put(cpu+'CPU.event/table_use.original',scope='WF_SUMMARY_ONLY',run=g['RUN'],prepared=prepared,
            manifest=g['MANIFEST'],handler=hashof('other' if kind=='handler' else 'handler'),
            receiver=hashof('receive'),expiry_ns=120,first_read=g['OWNER28'],request=hashof('request'),
            downstream_release=False,restriction='recipient27 only, no keys, rows or private tables')
        put(cpu+'CPU.event/operator.original',op='wrong' if kind=='operator' else g['THREAD'],
            authority=g['OWNER28'],observation=hashof(4),operator_record=hashof(5))
        put(cpu+'CPU.claim',authority=hashof('decision'),grant=hashof('grant'),at=3)
        plan=hashof('plan')
        put(r+'start.json',authority=hashof('grant'),at=4,plan=plan,argv=hashof('shell'),pid=15)
        prev=plan
        exits=[]
        role=('prelabel','seed','seed','seed','pool')
        for i in range(5):
            root=self.root+g['step'](i)+'/'
            t=6+i*5
            pid=31+i
            parent=(26 if i==2 and kind=='parent' else 25)
            start=put(root+'start.json',index=i,parent=parent,plan=plan,previous=prev,at=t,argv=hashof('fd'),boot=hashof('boot'))
            extra={}
            seed=None
            if i==0:files={str(k):hashof(k) for k in range(4)}
            elif i==4:
                files={k:hashof(k) for k in ('THRESHOLD_PRIVATE.json','CENSUS.json','NATIVE_DESCRIPTIVE.json')}
                for k,b in [('CORE_PRIVATE.json',core),('SUPPLEMENT_PRIVATE.json',side)]:
                    files[k]=sha(b)
                    self.data[root+'private/'+k]=b
            else:
                seed=self.s[i-1]
                if i==2 and kind=='seed':seed=self.s[0]
                files={k:hashof((seed,k)) for k in g['MEMBERS']}
                if i==2 and kind=='member':del files['REDUCED.bin']
                extra=dict(draw=[hashof(1)],reservation=hashof(12),qualification=hashof(13))
            commit=put(root+'commit.json',start=start,pid=pid,parent=parent,role=role[i],seed=seed,plan=plan,
                       previous=prev,at=t+1,files=files,hwm_kib_at_commit=50,**extra)
            wait=put(root+'wait.json',pid=pid,parent=parent,at=t+2,rc=int(kind=='rc' and i==3),start=start)
            prev=put(root+'exit.json',pid=pid,rc=0,wait=wait,commit=commit)
            exits.append(prev)
        internal=put(self.root+'internal.json',plan=plan,exits=exits,at=40,downstream_release=False)
        shell=put(r+'shell.json',pid=16,rc=0,at=41,argv=hashof('shell'),grant=hashof('grant'))
        put(r+'internal_wait.json',waits=dict(shell_wait=shell,shell_rc=0,outer_wait=hashof('log'),outer_rc=0),
            internal=hashof('different') if kind=='internal' else internal,at=42,downstream_release=False)
        if kind=='gap':del self.data[self.root+g['step'](2)+'/commit.json']
        if kind=='noreg':del self.data[cpu+'CPU.registration.json']
        if kind=='nocore':del self.data[self.root+'pool/private/CORE_PRIVATE.json']
        if kind=='noside':del self.data[self.root+'pool/private/SUPPLEMENT_PRIVATE.json']
        if kind=='changed':self.data[self.root+'pool/private/CORE_PRIVATE.json']+=b' '
    def read(self,k):
        if k not in self.scope or k in self.seen:raise AssertionError('scope')
        self.seen.add(k)
        if k not in self.data:raise self.g['Missing']()
        return self.data[k]
