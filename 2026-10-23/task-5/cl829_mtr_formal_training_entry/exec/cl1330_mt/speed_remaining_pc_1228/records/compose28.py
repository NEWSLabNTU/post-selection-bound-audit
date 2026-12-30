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
def refs(k):
    v=(tc/(k+'.md')).read_text(encoding='utf-8-sig').splitlines()
    return {x.split(' | ')[0]:(root/x.split(' | ')[2][3:],x.split(' | ')[3]) for x in v if x.startswith('C') and ' | sha | T5' in x}
def admin(r,k):
    f,h=r[k];b=f.read_bytes();ck(k+' '+f.name,sha(b),h)
    return b.decode('utf-8-sig').splitlines()
def excerpts(tag,v,rx):
    say('ADMIN',tag)
    for i,l in enumerate(v,1):
        if l.startswith(chr(96)*3+'claims') or l.startswith(chr(96)*3+'access'):break
        if l and re.search(rx,l) and not re.search('private|sealed|^python |受限目录|^SUPERSEDED',l,re.I):say(tag,i,clean(l)[:670])
def clean(s):
    s=re.sub(r'(?i)[a-z0-9]{30,}', '[pin]',s)
    s=re.sub(r'(?i)(?:[a-z]:|T5)?[/\\][^ ，。；\]\)）\n]*?(?:private|restricted|sealed|custody_27|handoff02)[^ ，。；\]\)）\n]*','[protected]',s)
    s=re.sub(r'(?<!\w)[+-]?\d+\.\d+(?:[eE][-+]?\d+)?','[fraction]',s)
    return s
r=refs('DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228')
old=mt/'speed_custody_pc_1227'
p=refs('DISPATCH_MTR_SPEED_CUSTODIAN_20261227')

import difflib
ck('basis',sha((rec/'WHY_REMAINING_28.txt').read_bytes()),'1ca2e9f5d1d232f8b6c2a4c6114743f3224780f1ca827acd0dea2bb574f18ce7')
held={}
def raw(key):
    f,h=(r if key in r else p)[key]
    b=f.read_bytes()
    ck(key+' '+f.name,sha(b),h)
    return b
def body(k):return raw(k).decode('utf8')
change=[]
def add(key,name,s):
    where=home/name
    b=s if type(s)==bytes else s.encode('utf8')
    if name.endswith('.py'):compile(b,str(where),'exec')
    with where.open('xb') as f:f.write(b)
    ck(name+' created',sha(where.read_bytes()),sha(b))
    held[name]=sha(b)
    f=(r if key in r else p)[key][0]
    change.extend(difflib.unified_diff(body(key).splitlines(True),b.decode().splitlines(True),str(f.relative_to(root)),str(where.relative_to(root))))
for i,name in [('C2722','admin27.py'),('C2723','planted_admin.request'),('C2729','records/exit27.py')]:
    add(i,name,raw(i))
# Generate two narrow projections from the locked source. No change to the full formal branch.
base=body('C505')
a=base[base.index('def unpack('):base.index('def mean_seed(')]
a=a.replace('def unpack(','def single_unpack(').replace('def checked_rows(','def single_checked_rows(')
a=a.replace('    out={}\n    for seed,state',"""    arms=(C,G,S,N)
    total=('baseline',*arms,'S_choice')
    flags=(*arms,'replaceable')
    out={}
    for seed,state""")
a=a.replace('zip(names,(TOTAL,FLAGS,MAIN))','zip(names,(total,flags,MAIN))')
a=a.replace('    result=[]\n    n=len(f)', '    arms=(C,G,S,N)\n    result=[]\n    n=len(f)')
a=a.replace('in ARMS','in arms').replace("(('S_choice',S),('Sdonor_choice',D))","(('S_choice',S),)")
a=a.replace('    return out\n','    return out\n')
z=body('C706')
z=z.replace('    rec=unpack(handed,buffers,passes,roster,prefix,eps)\n    rows=checked_rows(rec,passes,own,f,{} if fold_counts is None else fold_counts)',"""    need(primary is None,'ineligible-direct-row')
    # The three-seed fallback still needs donor increments and true gate/choice checks.
    # The pre06 mode only has speed reductions. Never project donor fields there.
    load,check=(unpack,checked_rows) if mode=='three' else (single_unpack,single_checked_rows)
    rec=load(handed,buffers,passes,roster,prefix,eps)
    rows=check(rec,passes,own,f,{} if fold_counts is None else fold_counts)""")
z=z.replace('stationary=None,donor=None','stationary=None').replace('middle_high=extra,donor=donor(rows,own,draws,eps,primary,passes)','middle_high=extra')
z+='\n\n# Source: post27.unpack and checked_rows, restricted to pre06 speed columns.\n'+a
add('C706','reduce_remaining28.py',z)
u=body('C808')
u=u.replace('MT/"speed_join_pc_1227"/"reduce_join.py"','HERE/"reduce_remaining28.py"').replace(p['C706'][1],held['reduce_remaining28.py'])
u=u.replace('"stationary","middle_high","donor"','"stationary","middle_high"').replace(' and set(a["donor"]) == {"all","own"}','')
add('C808','route28.py',u)
z=body('C2724').replace("M/'speed_route_pc_1227/join_route27.py'","M/'speed_remaining_pc_1228/route28.py'")
z=z.replace(p['C808'][1],held['route28.py']).replace(p['C706'][1],held['reduce_remaining28.py'])
add('C2724','custody28.py',z)
z=body('C2725')
z=z[:z.index("    demand(set(a['stationary'])")]+"""    demand(set(a)=={'scope','passers','unit','fallback','fold_counts_checked',
                    'stationary','middle_high'} and
           set(a['stationary'])=={'P10','near_stationary'},'unsupported-claim')
    wanted={'stationary':a['stationary'],'middle_high':a['middle_high']}
"""+z[z.index("    if k<2:"):]
add('C2725','peer28.py',z)
def imports(x):
    return x.replace('from peer27 import','from peer28 import').replace('from custody27 import','from custody28 import').replace('from office27 import','from office28 import').replace('from lab27 import','from lab28 import')
add('C2726','office28.py',imports(body('C2726')))
z=imports(body('C2727')).replace("bucket=root+'/records_%d/'%seed","bucket=root+'/records_%d'%seed")
z=z.replace('def independent(r,t,c):','def hand_control(r,t,c):')
z+="""
def independent(r,t,c):
    # Original direct-row control remains test-only. It cannot enter the live review schema.
    original=hand_control(r,t,c)
    return dict(original,expected={k:v for k,v in original['expected'].items() if k!='donor'})
"""
add('C2727','records/lab28.py',z)
z=imports(body('C2728'))
z=z.replace('        x=run(h)',"""        # Passive single-worker observation. No injected numerical function or extra fetch.
        def watch(frame,event,arg):
            if event!='call':return
            name=frame.f_code.co_name
            if name not in ('decode','donor','paired_point'):return
            if Path(frame.f_code.co_filename).name!='post27.py':return
            if name=='decode':
                f=frame.f_locals
                proof.append([f['name'],list(f['subset'])])
            else:
                direct_calls.append(name)
        sys.setprofile(watch)
        try:x=run(h)
        finally:sys.setprofile(None)""")
z=z.replace('    lab=Lab()', '    proof,direct_calls=[],[]\n    lab=Lab()').replace('admin=lab.admin,items=lab.log,accepted=h.confirmations','admin=lab.admin,items=lab.log,accepted=h.confirmations,columns=proof,direct=direct_calls')
add('C2728','records/worker28.py',z)

z=imports(body('C2730')).replace("'worker27.py'","'worker28.py'")
z=z[:z.index('bound=')]+'bound='+repr(held)+'\n'+z[z.index('import time,copy,subprocess'):]
z=z.replace("from lab28 import build,independent,tag","from lab28 import build,independent,tag,hand_control\nfrom admin27 import project")
z=z.replace("        ck('positive independent confirmations'", """        ck('no direct row in aggregate','donor' in parse(data),False)
        ck('positive independent confirmations'""")
z=z.replace("    if n:\n        keys=", """    ck(which+' retired direct functions',w['direct'],[])
    if n:
        # Keep true donor gates only for the shared formal fallback, never for single speed.
        stats=[fields for name,fields in w['columns'] if name=='F_statistics' and len(fields)>1]
        flags=[fields for name,fields in w['columns'] if name=='F_acted' and len(fields)>1]
        core=['C|F0','CG|F0','S|F0','N6|F0']
        allarms=core[:3]+['Sdonor|F0']+core[3:]
        ck(which+' statistics projection',stats,[['baseline']+core+['S_choice']]*2+
           ([['baseline']+allarms+['S_choice','Sdonor_choice']]*3 if ok else []))
        ck(which+' gate projection',flags,[core+['replaceable']]*2+
           ([allarms+['replaceable']]*3 if ok else []))
        keys=""")
z=z.replace("                say(which,'review'", """                ck(which+' no direct row in batch '+str(args[1]),'donor' in parse(raw),False)
                say(which,'review'""")
z=z.replace("for key,pin in bound.items():ck(key+' after'",'''# Separate interface-only synthetic pair. A single shared stage spelling is changed.
def interface(stage):
    seed=20261006
    root0='/pc/interface'
    folders=[root0+'/records_20261006'+stage]
    receipts={a:tag(a) for a in ['F','F_statistics','F_product','F_acted']}
    c=wire(dict(folders=folders,rc=0,err='',out='seed 20261006, 50 windows, gate passed\\nF ACCEPTED, C accepted\\n'))
    h=wire(dict(seed=seed,release=tag('r'),handed=dict(seed=seed,index=tag('i'),receipts=receipts),
                open=[],differs=[],closed='by the process of the read',acceptance=0,judged='none',folders=folders))
    try:value=project(c,h,seed,root0,50,H(c))['location']
    except ValueError as e:value=str(e)
    return value
ck('interface canonical stage',interface('/stage_01'),'single-scope')
ck('interface duplicate separator',interface('//stage_01'),'stage')
# Hand comparisons only. These are new local constant examples, no custody read or draw.
from fractions import Fraction
for r0,total in zip(ROLES,[(13,),(10,),(11,12,13)]):
    orig=hand_control(r0,'control','example')['expected']
    new=independent(r0,'control','example')['expected']
    ck(r0+' remaining hand entries exactly preserved',wire(new)==wire({k:v for k,v in orig.items() if k!='donor'}),True)
    ck(r0+' direct control supports',sorted(orig['donor']),['all','own'])
    for sup in ('all','own'):
        den=len(total)*50
        st=Fraction(sum(total)*50,den)
        dt=Fraction(12*den,den)
        diff=Fraction(sum((x-12)*50 for x in total),den)
        ck(r0+' '+sup+' exact two-arm identity',diff,st-dt)
        pt=float(diff)
        ck(r0+' '+sup+' original hand control',orig['donor'][sup],
           dict(paired=dict(point=pt,n=50,A95=[pt,pt],missing=None),S_mm=float(st),Sdonor_mm=float(dt),
                independent_S='not_evidenced',independent_Sdonor='not_evidenced'))
for key,pin in bound.items():ck(key+' after' ''')
z=z.replace("ck(key+' after' ,","ck(key+' after',")
z=z.replace('import time,copy,subprocess','import time,copy,subprocess,traceback\nsys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)')
add('C2730','records/verify_remaining28.py',z)
with (rec/'changes28.diff').open('xb') as f:f.write(''.join(change).encode('utf8'))
with (rec/'build28.json').open('xb') as f:f.write(json.dumps(held,indent=2).encode())
say('CREATED',held)
ck('after',sha(src.read_bytes()),sys.argv[1])
