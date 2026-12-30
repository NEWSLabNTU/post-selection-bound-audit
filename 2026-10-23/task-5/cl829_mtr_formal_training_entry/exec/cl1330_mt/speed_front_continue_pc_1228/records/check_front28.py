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
r=refs('DISPATCH_MTR_SPEED_FRONT_PC_20261228')
p=refs('DISPATCH_MTR_SPEED_CUSTODIAN_20261227')
prev=mt/'speed_remaining_pc_1228'
rport={'C1013':(mt/'main_held_pc_1227/receive_after_timeout.py','e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89'),'C920':(root/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')}

import subprocess
from datetime import datetime
pins={
    home/'front28.py':'4f2b4998ba4bcc8adf542cc54d342232ce24ac8df6daa02cbd3b7bd5a6884316',
    rec/'fixture28.py':'ec925ea9f71f714c7037c6751c23055e668aab9d1d9e653152d7d76064876e60',
    rec/'emitter28.py':'490721f28b898bb4f25293bcb4fd2d475ddc2a7a7cbdf35ba56a6cec785f9c68',
    home/'PLAN_FRONT_28.md':sys.argv[2],
    home/'CLAIMS_PLAN_FRONT_28.txt':sys.argv[3],
    src:sys.argv[1]}
for tag in ('C2890','C2891','C2892','C2893','C2894','C2895','C2896'):
    f,h=r[tag];pins[f]=h
for tag in ('C505','C630','C640'):
    f,h=p[tag];pins[f]=h
for f,h in rport.values():pins[f]=h

def frozen(when):
    for f,h in pins.items():ck(when+' '+f.name,sha(f.read_bytes()),h)

bind(home/'PLAN_FRONT_28.md',sys.argv[2],home/'CLAIMS_PLAN_FRONT_28.txt',sys.argv[3])
frozen('before')
sys.path[:0]=[str(home),str(rec)]
import front28 as w
import fixture28 as lab

ck('historical CHECK', w.ORIGINAL, admin(p,'C332')[198].split(' | ')[-1])
ck('port', w.PORT,rport['C920'][1])
ck('no station invocation',w.__name__,'front28')
group=rec/'isolated28'
group.mkdir()

def new(case):
    base=group/case
    base.mkdir()
    return lab.Fiction(base,case)

def first(case,expected,n):
    a=new(case)
    holder=w.FrontHolder(a.desk,a.desk,a)
    holder.acquire(w.j.SCOPE,w.CODE)
    sys.setprofile(a.observe)
    try:
        raw=holder.admin(lab.ticket,'planted')
        verdict='ready'
    except ValueError as exc:
        verdict=str(exc)
    finally:
        sys.setprofile(None)
    ck(case+' decision',verdict,expected)
    ck(case+' physical reads',a.log,lab.order[:n])
    ck(case+' unchanged objects',a.identity,[[True,True]] if expected=='ready' else [])
    ck(case+' pending pair after return',len(holder.io.pending),0)
    ck(case+' phase',holder.phase,'reading' if expected=='ready' else 'retired')
    ck(case+' physical count',len(holder.used),n)
    ck(case+' no adoption',(a.desk.place/'accepted.json').exists(),False)
    if expected=='ready':
        ck('projection',sha(raw),lab.lease['admin_pins'][0])
        ck('next reads queued only',[key[-1] for key,name,h in holder.q],
           ['F_acted','INPUT','F_statistics','F_product'])
        ck('no premature follow-up',a.desk.identities,['planted'])
        ck('no premature receipt',a.desk.peer.done,[])
    say(case,'source callbacks',a.ops)

first('one-buffer','ready',9)
first('check','first-check',1)
first('owner','custodian',0)
first('channel','channel',0)
first('revoke','revoked',1)

def control(case):
    a=new(case)
    d=a.desk
    lease=d.claim(w.j.SCOPE,w.CODE)
    acks=[]
    for k,role in enumerate(w.ROLES):
        d.open_role(lab.ticket,role,tuple(acks))
        if k==2:
            ck(case+' primary source',d.primary(lab.ticket,tuple(acks)),lab.point)
        blob=lab.mock_summary(k)
        mode='three' if k==2 else 'pre06'
        seeds=list(w.SEEDS if k==2 else w.SEEDS[:1])
        ref=lease['case_pins'][k]
        pin=sha(w.wire([lab.ticket,list(w.CODE),role,lease['admin_pins'][k],ref,mode,seeds,sha(blob)]))
        z=dict(role=role,case_pin=ref,review_pin=pin,mode=mode,seeds=seeds,status='passed')
        try:
            reply=d.verify(lab.ticket,k,z,blob)
        except ValueError as e:
            ck('only intended review negative',(case,k,str(e)),('review',1,'review-values'))
            ck('one approval and no formal',(d.peer.done,d.identities,d.has_ref),
               (acks,['planted','blank'],False))
            ck('no rejected closure',(d.place/'accepted.json').exists(),False)
            return
        ck(case+' '+role+' ack',reply,(lab.ticket,role,pin,'accepted'))
        acks.append(pin)
    ck(case+' peer accepted all',len(acks),3 if case!='review' else 1)
    ck(case+' reference calls',sum(op=='contrast' for who,op in a.ops),3)
    ck(case+' no record or admin I/O',a.log,[])
    return a,blob,acks

control('review')
def terminal(case,expect,why):
    a,blob,acks=control(case)
    d=a.desk
    link=w.Foreground(d)
    code=11 if case=='downstream' else 0
    argv=[sys.executable,'-IB',str(rec/'emitter28.py'),str(code)]
    say('PC foreground',case,argv)
    begin=datetime.now().astimezone().isoformat()
    q=subprocess.run(argv,input=blob,capture_output=True,check=False)
    end=datetime.now().astimezone().isoformat()
    ck(case+' child',q.returncode,code)
    ck(case+' raw exit pair',[sha(q.stdout),sha(q.stderr)],[sha(blob),sha(b'')])
    rc=2 if case=='wrapper' else 0
    m=dict(n='PC-slot',host='PC-only',start=begin,end=end,rc=q.returncode,
           request_sha256=sha(lab.request),stdout_sha256=sha(q.stdout),stderr_sha256=sha(q.stderr))
    meta=json.dumps(m,indent=1).encode()
    row=w.wire(m)+b'\n'
    a.completion=dict(peak=2048,binding=[lab.ticket,sha(lab.request),w.PORT,'PC-slot',
                  sha(meta),sha(row),len(q.stdout),sha(q.stdout),len(q.stderr),sha(q.stderr),rc,acks])
    if case=='index':
        row=w.wire(dict(m,host='other'))+b'\n'
    if case=='receipt':
        a.completion['binding'][0]=lab.pin('other-ticket')
    raw=q.stdout[:-1] if case=='truncated' else q.stdout
    echo=q.stdout.decode()+'\n[ssh_log] #PC-slot host=PC-only rc=%s\n'%code
    link.streams['stdout.txt'].write_bytes(raw)
    link.streams['stderr.txt'].write_bytes(q.stderr)
    try:
        result=link.returned(rc,meta,row,echo,'',lab.request)
        verdict='accepted'
    except ValueError as exc:
        verdict=str(exc)
    ck(case+' terminal',verdict,expect)
    ck(case+' closed',[link.used,d.phase],[True,'closed'])
    for name,original in [('port.meta',meta),('port.index',row),('stdout.bin',raw),('stderr.bin',q.stderr)]:
        ck(case+' saved '+name,sha((d.place/name).read_bytes()),sha(original))
    proof=w.parse((d.place/'meta.json').read_bytes())
    ck(case+' actual ports',[proof['wrapper_rc'],proof['rc'],proof['reason']],[rc,code,why])
    ck(case+' adoption',(d.place/'accepted.json').exists(),expect=='accepted')
    if expect=='accepted':
        ck(case+' effective summary',result,sha(blob))
        ck(case+' accepted binding',w.parse((d.place/'accepted.json').read_bytes()),
           dict(ticket=lab.ticket,summary=sha(blob),receipts=acks))
    say('PC observer',case,begin,end,'source callbacks',a.ops)

terminal('full','accepted','bound')
terminal('receipt','exit','receipt')
terminal('index','exit','port')
terminal('truncated','exit','receipt')
terminal('downstream','exit','downstream')
terminal('wrapper','exit','wrapper')
frozen('after')
say('RESULT: PASS')
