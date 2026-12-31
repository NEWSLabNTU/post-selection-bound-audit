import sys,hashlib,datetime
from pathlib import Path
d=Path(__file__).resolve().parent
a=Path.cwd()/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
 print(k,repr(x),'expected',repr(y))
 if not x==y: raise ValueError(k)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ck("own",sha(Path(__file__)),sys.argv[1])
claim=a/'CLAIMS_DT_INSTALL_31B3.txt'
doc=a/'DT_INSTALL_31B3.md'
ck('exists',claim.is_file(),True)
cl=claim.read_text(encoding='utf-8-sig').splitlines()
ck('last', cl[-1], 'RESULT: PASS')
h='8fb92aba00be4e6080d91fc0b44bf062897cb00df3d718262171d506f106d012'
ck('receipt',cl[1],'draft sha256 after fill: '+h)
ck('order',sha(doc),h)
ck('claims',sha(claim),'5e4b321670cf88c7897a24fc20eeb5e8cdf621de3a7e646a0e4d8e542bce65cd')
ck('software',sha(d/'records/software.json'),'7adf838fba14938675a2547e5580ae54de8868cb594a8b1393a04cc06e752a8a')
ck('control',sha(d/'records/control.json'),'e97bbdfee1a3154e4faf60a20ac68a287e1472ca2da5416069c334c4bf37b529')
ck('installation evidence',sha(d/'records/first_31b03_original.post'),'cff2e280adfcea81ceedfb2fda955b14c47581feb8a40281ef645eb726692beb')
ck('readback','outer=0 inner=0 verified software only' in (d/'records/first_31b03_original.post').read_text('utf8'), True)
# PC occupancy only. No original journal payload, business projection or dispatch.
def occupancy():
 import contextlib, io, json
 w=d/'work'
 pairs=json.loads((d/'records/control.json').read_bytes())['files']
 role=w/pairs['binding_31b03.py'][0]
 ck('binding',sha(role)=='30b7ec3bceca43952710431cfb34a469e215bb6928cc1f6d4df50d884a3f9323' and role.resolve()==role, True)
 sys.path.insert(0,str(role.parent))
 with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
    import binding_31b03 as b
    p=b.port
    p.z.flags()
    origin=Path(b.__file__)==role and b.KEY==('DenseTNT','control-supervise','P12_DT_31B03','P12_DT_31B_AUDIT03',2)
 ck('bound role',origin,True)
 with p.x.locked() as (root,user):
    ck('only software markers',{f.name for f in root.iterdir()}=={'ssh_log','ssh_log.py','prepared.json',
       'INSTALL_31B3.sh','issued1.json','registration1.json','wait1.json','retained1.json','outer1.out','outer1.err'},True)
    ck('one local log slot only',{f.name for f in (root/'ssh_log').iterdir()}=={'index.jsonl',p.j.serial(1)},True)
    support=root.with_name(root.name+'_support')
    with p.p.held(support,user):
        for i,name in enumerate((p.PAGE,p.ACK,'business31b')):
            try:(support/name).lstat()
            except FileNotFoundError:free=True
            else:free=False
            ck('free role '+str(i),free,True)
 print('PROTECTED LOCK RELEASED. No dispatch or claim.',datetime.datetime.now().astimezone().isoformat())
try:occupancy()
except BaseException as e:
 print('HOLD',type(e).__name__)
 raise SystemExit(1)
