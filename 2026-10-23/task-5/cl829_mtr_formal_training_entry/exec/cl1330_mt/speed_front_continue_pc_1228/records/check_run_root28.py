from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)


o=["CUSTODY_AND_ROOT_CONTINUE_20261228","20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b","8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce"]
ds=order(*o)
tab={p[0]:(root/p[2][3:],p[3]) for p in (l.split(' | ') for l in ds) if len(p)==4 and p[1]=='sha' and p[2].startswith('T5'+chr(92))}
def known(k):
    f,h=tab[k]
    raw=f.read_bytes()
    ck(k+' '+f.name,sha(raw),h)
    return raw

import ast
old={"custody28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/custody28.py","7deb979f16d0dc71e79026e59c5919255facd6f3d7a122bf3aef9e33609e1f4f"],"office28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/office28.py","c60acf4c748a4835b95e4b062e8ce27beb94ba481d2987c9545b5df1c654c1f7"],"peer28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/peer28.py","64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d"],"route28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/route28.py","7648664b1b2b6ccf3c96968beadd0d89e031e2f9f7c6491d5aaebe23226f33ed"],"reduce_remaining28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/reduce_remaining28.py","c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5"],"admin27.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_remaining_pc_1228/admin27.py","1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92"],"speed27.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_pc_1227/speed27.py","40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0"],"segments.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_pc_1227/segments01/segments.py","2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09"],"post27.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/postjoint_pc_1227/post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],"front28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/front28.py","4f2b4998ba4bcc8adf542cc54d342232ce24ac8df6daa02cbd3b7bd5a6884316"],"admission28.py":["cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/admission28.py","f21271d1f40c0227b0bace3353a77a05008bc77bf4890f6a71f887094535796c"]}
new={"custody28.py":"55ae2af573fa8d39379e0f16d5bbe347d0ef3ed57be7eea1a2972a40793b96e4","office28.py":"c60acf4c748a4835b95e4b062e8ce27beb94ba481d2987c9545b5df1c654c1f7","peer28.py":"64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d","route28.py":"182463c2b7b0cb53d4d4b1a61fa6f5bd440dc6ba09374ca4ba26358b3bb7d029","reduce_remaining28.py":"c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5","admin27.py":"1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92","speed27.py":"acd40d5fd085f99f6f5980bf71f18343e72b03a64f349671a828d009e9c14c19","front28.py":"e27e167ddd843421d998cb9af0af08fa13330df17a91b499606db2aa519a929c","admission28.py":"24e5523562707e714e17ab09f33a317a634ce36ed827894e0ce05b737ad62ae0","root_chain28.diff":"3ca48a8807cef93339d8b914b0179bbf1aa1a7bb6336ffd3f508ca17ea073028","root_versions28.json":"460ea2c8ddb3159a4af705d02d840bd5413f7d418e4bbb98a6a501b68dc734fe"}
version=mt/'speed_root_pc_1228'
bind(home/'PLAN_RUN_ROOT_28.md',sys.argv[2],home/'CLAIMS_PLAN_RUN_ROOT_28.txt',sys.argv[3])
def bound(label):
    for name,h in new.items():
        file=(version if name.endswith('.py') else version/'records')/name
        ck(label+' new '+name,sha(file.read_bytes()),h)
    for name,(path,h) in old.items():ck(label+' previous '+name,sha((root/path).read_bytes()),h)
    for file,h in [(src,sys.argv[1]),(home/'PLAN_RUN_ROOT_28.md',sys.argv[2]),(home/'CLAIMS_PLAN_RUN_ROOT_28.txt',sys.argv[3])]:
        ck(label+' '+file.name,sha(file.read_bytes()),h)
bound('before')
fetch=known('C3183').decode('utf8').splitlines()
launch=known('C3182').decode('utf8').splitlines()
original=known('C3101')
fixed=(version/'speed27.py').read_bytes()
def names(b):
    return {x.targets[0].id:ast.literal_eval(x.value) for x in ast.parse(b).body if isinstance(x,ast.Assign)
            and isinstance(x.targets[0],ast.Name) and x.targets[0].id in ('ROOTS','CASES','SEEDS','RUN1','MADE_CODE')}
base=names(original)
roots=tuple(fetch[1].split(' ',1)[1]+'/'+v.rsplit('/',1)[0] for v in fetch[2].split('ls ')[-1].split())
ck('launch literal run',[v.count('$PWD/run') for v in (launch[19],launch[20],launch[22])],[1,1,1])
ck('two authored roles',tuple(r.split('/')[-3:] for r in roots),(['run','planted','root'],['run','blank','root']))
ck('new source and immutable formal and identifiers',names(fixed)==dict(base,ROOTS=roots+base['ROOTS'][2:]),True)
ck('different lines',[i for i,(a,b) in enumerate(zip(original.splitlines(),fixed.splitlines()),1) if a!=b],[26,27])
restored=fixed
for i,r in enumerate(roots):restored=restored.replace(r.encode(),base['ROOTS'][i].encode())
ck('restore two constants only',sha(restored),sha(original))
# No official entry point: only imports and synthetic pure routing guards.
sys.path.insert(0,str(version))
import admission28
from front28 import j,s,CODE,wire
from admin27 import project
ck('source folder',Path(s.__file__).resolve()==version/'speed27.py',True)
ck('linked route and speed',tuple(CODE[:2]),(new['route28.py'],new['speed27.py']))
ck('dependency pins unchanged',tuple(CODE[2:]),tuple(old[k][1] for k in ('segments.py','reduce_remaining28.py','post27.py')))
ck('literal authority',(s.ROOTS[:2]==roots,s.ROOTS[2]==base['ROOTS'][2]),(True,True))
def demo(name):return sha(('pc-only-demo/'+name).encode())
seed=20261006
arms=('F_statistics','F_acted','F_product')
pins={n:demo(n) for n in (*arms,'F')}
handed=dict(seed=seed,index=demo('index'),receipts=pins)
def check(k,variant,path,want):
    role=base['CASES'][k]
    single=roots[k]+'/records_20261006/stage_01'
    # Common folder is the sole logical field. Both representations of the
    # same synthetic handoff get that string to avoid testing a disagreement.
    c=wire(dict(rc=0,err='',out='seed 20261006, 1 windows, gate passed\nF ACCEPTED, C accepted\n',folders=[path]))
    h=wire(dict(handed=handed,seed=seed,release=demo(role),open=[],differs=[],closed='by the process of the read',
                acceptance=0,judged='none',folders=[path]))
    v=None
    try:
        v=project(c,h,seed,s.ROOTS[k],1,sha(c))
        answer='accepted'
    except ValueError as exc:
        answer=str(exc)
    ck(role+' '+variant+' administration',answer,want)
    z=dict(seed=seed,handed=handed,evidence=sha(h),latest_complete=True,folders=[path],
           final={arm:dict(name=arm,sha256=pins[arm],copies=1,folder=path) for arm in arms})
    x=dict(role=role,root=roots[k],release=demo(role),administrative=demo('body'),entries=[z])
    routed=None
    try:
        routed=j._route_files(x,role,s.ROOTS[k],(seed,),{},None)
        answer2='accepted'
    except ValueError as exc:
        answer2=str(exc)
    ck(role+' '+variant+' member routing',answer2,want)
    if want=='accepted':
        ck(role+' exactly one folder',v['folders']==[single],True)
        ck(role+' three fixed destinations',routed=={(seed,n):(n,single+'/'+n,pins[n]) for n in arms},True)
    else:
        ck(role+' '+variant+' no projection and no destinations',(v,routed),(None,None))
for k,r in enumerate(roots):
    leaf='/records_20261006/stage_01'
    check(k,'original',r+leaf,'accepted')
    check(k,'missing-run',base['ROOTS'][k]+leaf,'stage')
    check(k,'double-run',r.replace('/run/','/run/run/')+leaf,'stage')
    check(k,'other-role',roots[1-k]+leaf,'stage')
    check(k,'other-batch',r.replace('pre06_b01','pre06_b02')+leaf,'stage')
    check(k,'different-seed',r+leaf.replace('20261006','20261007'),'stage')
    check(k,'wrong-stage',r+leaf.replace('stage_01','stage_00'),'stage')
bound('after')
say('RESULT: PASS')
