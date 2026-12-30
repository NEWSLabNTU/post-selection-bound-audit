"""Only fabricated metadata and in-memory file descriptors. No real data or sites."""
import ast,hashlib,importlib,io,json,stat,sys
from types import SimpleNamespace as NS
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def ck(label,want,got):
    ok=want==got
    print(label,'expected',want,'observed',got,'MATCH' if ok else 'HOLD',file=o,flush=True)
    if not ok:raise SystemExit(2)
def source(path,want):
    b=path.read_bytes()
    ck(path.name,want,sha(b))
    return b
def refusal(label,want,fn):
    result='NO_REFUSAL'
    try:fn()
    except ValueError as e:result=str(e)
    ck(label,want,result)
def load():
    for path,h in [["cl1328_wf_origin/p12_29h/wf29h.py","9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f"],["cl1328_wf_origin/p12_29h/wire29h.py","b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"]]:
        source(T/path,h)
    source(D/'custody_i.py','771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6')
    source(D/'origins_i.py','1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392')
    tree=ast.parse(source(D/'test_request_r2.py','eb31690ae110b2ead3e296d3eefb24ec6d40342af315bb423a0e36f9bb163e98'))
    fs,=[n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='FS']
    exec(compile(ast.Module(body=[fs],type_ignores=[]),'virtual_io','exec'),globals())
    sys.path.insert(0,str(D.parents[2]))
    c=importlib.import_module('p12_29h.fit_h.29i.custody_i')
    ck('module',True,Path(c.__file__).resolve()==D/'custody_i.py')
    return c

def lines(rows):
    return b''.join(c.w.canon(r)+b'\n' for r in rows)

class Authority:
    def __init__(self,fs,case):
        self.fs=fs
        self.case=case
        self.called=0
        self.proofs=[]
    def take_scope(self,scope,pid,executable,lock,manifest,build,roles):
        self.called+=1
        return (self.case!='process' and self.called==1 and pid==37 and executable=='test-only'
                and scope==c.SCOPE and lock==c.w.CODE_LOCK and manifest==self.fs.route['manifest_pin']
                and build==self.fs.route['build'] and roles==c.ROLES)
    def prove_whole(self,scope,role,name,h,path):
        self.proofs.append((role,name))
        ck('pre-open '+role,True,path not in self.fs.opens and scope==c.SCOPE and
           self.fs.allowed.get(path)==h)
        return self.case!='deny-'+role

def example(case):
    fs=FS('normal')
    c.os=fs
    c.process=lambda:(37,'test-only')
    c.R=fs.route
    base=c.R['fixed']
    anchors={}
    stage=[dict(superset_index=i,scenario_id=s,sdc_id='ego'+s) for i,s in enumerate(('Z','M','B','A'))]
    hole=[dict(superset_index=1,scenario_id='M' if case!='pair' else 'Z')]
    fs.tree[base['stage']]=lines(stage)
    fs.tree[base['excluded']]=lines(hole)
    if case=='rank':stage[2]['superset_index']=3;fs.tree[base['stage']]=lines(stage)
    rows=[]
    for i,key in enumerate(('A','B','Z')):
        k=dict(recording_id=key,center_id='ego'+key,anchor_us=40+i)
        wid=sha(c.w.canon(k))
        anchors[key]=wid
        rows.append(dict(vehicle_day=key,key=k,window_id=wid))
        fs.tree['/test/'+wid+'.npz']=('history'+key).encode()
    if case=='anchor':rows[0]['key']['anchor_us']=39
    fs.tree[base['cache']]=c.w.canon({'windows':rows})
    roots={tag:'/model/'+tag+'/ledger' for tag in c.w.SEEDS}
    code=sha(c.w.canon(sorted((key+'.py',pin) for key,pin in c.R['code'].items())))
    cfg={}
    for tag,root in roots.items():
        headers={}
        for slot in ('HEADER','INDEX'):
            path=root+'/'+slot+'.json'
            base[tag[-2:]+'_'+slot]=path
            fs.tree[path]=(tag+slot).encode()
            headers['ledger/'+slot+'.json']=sha(fs.tree[path])
        for key,wid in anchors.items():
            fs.tree[root+'/'+wid+'.npz']=(tag+key).encode()
        cfg[tag]={'path':root[:-7],'cache':sha(fs.tree[base['cache']]),'code':code,'header':headers}
    if case=='writer':cfg['20261007']['code']='0'*64
    fs.tree[base['F']]=c.w.canon(cfg)
    pins={n:sha(fs.tree[base[n]]) for n in ('stage','excluded','F','cache')}
    fs.files['F.json']=pins['F']
    fs.tree['/app/FILES.json']=c.w.canon(fs.files)
    c.R.update(build='synthetic',roots=roots,pins=pins,config_pin=pins['F'],
               manifest_pin=sha(fs.tree['/app/FILES.json']))
    fs.allowed={key:sha(b) for key,b in fs.tree.items()}
    if case=='chunk':
        fs.tree[roots['20261008']+'/'+anchors['Z']+'.npz']+=b'?'
    if case=='link':fs.case='link'
    scope=Authority(fs,case)
    def sink(b,parent):
        ck('attested',True,parent.attest_originals(b))
        # Axis Z,B,A. Full ranks A,B,M,Z. Cache A,B,Z.
        expected=sha(b'[["Z","B","A"],[0,2,3],[3,1,0],[2,1,0]]')
        ck('roster',expected,b.roster_pin)
        ck('exception',((1,'M'),),b.exclusions)
        def fetch(role,logical,path):
            h=fs.allowed[path]
            ck('granted '+role,True,parent.prove_member(role,logical,h))
            b=parent.read_once(role,logical,h)
            ck('original buffer '+role,True,type(b) is bytes and b==fs.tree[path])
            if case=='repeat':
                parent.read_once(role,logical,h)
        fetch('history-index','cache/INDEX.json',base['cache'])
        fetch('configuration','F.json',base['F'])
        for tag in c.w.SEEDS:
            for slot in ('HEADER','INDEX'):
                fetch('ledger-'+slot.lower(),tag+'/ledger/'+slot+'.json',base[tag[-2:]+'_'+slot])
        for key in ('Z','B','A'):
            leaf=anchors[key]+'.npz'
            if case=='order':
                parent.prove_member('history','cache/'+anchors['B']+'.npz',sha(b'historyB'))
            fetch('history','cache/'+leaf,'/test/'+leaf)
            for tag,root in roots.items():
                fetch('trajectory',tag+'/ledger/'+leaf,root+'/'+leaf)
        return dict(axis=('Z','B','A'))
    # Only the previously exercised wf29h assembler is replaced. Every new open,
    # digest, software comparison, proof order and closure is the delivered code.
    c.wf=NS(COUNTS=(4,1,3),assemble=sink)
    origin=c.Origin(scope)
    return origin,scope,fs,anchors

def run():
    global c
    c=load()
    origin,keeper,fs,anchors=example('ok')
    refusal('no early view','WF_UNREADY',lambda:origin.axis)
    ck('read result',('Z','B','A'),origin.read_cell()['axis'])
    ck('camera pins',True,origin.pins==tuple(anchors[s] for s in origin.axis))
    ck('clocks',(42,41,40),tuple(r.anchor_us for r in origin.anchors))
    ck('source axis',(0,2,3),tuple(r.superset_index for r in origin.anchors))
    ck('whole roles',22,len(keeper.proofs))
    ck('software and approved objects',27,len(set(fs.opens)))
    ck('no second open',27,len(fs.opens))
    ck('no open descriptors',{},fs.at)
    refusal('one view','WF_CONSUMED',origin.read_cell)
    for case,cause,opened in (('process','WF_SCOPE',0),('deny-excluded','WF_PRIOR_WHOLE',5),
             ('rank','WF_STAGE',7),('pair','WF_EXCLUSION_PAIR',7),
             ('anchor','WF_ANCHOR',8),('link','WF_OBJECT',8),('writer','WF_CONFIG',9),
             ('order','WF_CHUNK_ORDER',15),('repeat','WF_TICKET',8),
             ('deny-trajectory','WF_PRIOR_WHOLE',16),('chunk','WF_DIGEST',19)):
        origin,keeper,fs,_=example(case)
        refusal(case,cause,origin.read_cell)
        ck(case+' open frontier',opened,len(fs.opens))
        ck(case+' closed',{},fs.at)
        refusal(case+' no view','WF_UNREADY',lambda:origin.pins)
        refusal(case+' no implicit retry','WF_CONSUMED',origin.read_cell)
    print('RESULT: PASS',file=o)

with (D/'records/custody.txt').open('x',encoding='utf8',newline='\n') as o:run()
