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
orig=mt/'speed_front_pc_1228'
cont='CONTINUE_MTR_BOTH_LOCAL_20261228'
c=refs(cont)

def links(doc):
    lines=doc.read_text(encoding='utf-8-sig').splitlines()
    return {l.split(' | ')[0]:(root/l.split(' | ')[2][3:],l.split(' | ')[3])
            for l in lines if re.match(r'^C\d+ \| sha \| T5',l)}
q=links(p['C350'][0]);z=links(r['C2703'][0])
for key,links0 in [('C304',q),('C31',q),('C327',q),('C116',q),('C1732',z),('C1728',z),('C1541',z)]:
    file=links0[key][0]
    say('software',key,file.name)
    lines=admin(links0,key)
    for i,l in enumerate(lines,1):
        if re.search(r'(?i)HANDED|credential|members-v1|CHECK_20|CHECK_%|PRELABEL_|admin.*sha|sha.*admin|["\x27]receipts|latest|\.folders|stage_01|stage_0|claim\(|bind\(|ORDER_SHA|hand.*pin|location|REVIEW_PRE06',l):
            if not re.search('private|restricted|stdout|stderr|sealed',l,re.I):say(key,i,clean(l)[:230])
before=mt/'first_read_pre06/rehearsal'
code=mt/'first_read_two_kept/code'
for file in [before/'issue41.py',before/'pre06_54.py',before/'gate54.py',
             before/'run41.py',code/'prelabel41.py',code/'release41.py',
             mt/'sc_one_visit_pc_1227/visit_admin.py',mt/'sc_one_visit_pc_1227/accepted_admin.py']:
    b=file.read_bytes()
    say('PC software observed for provenance only',file.name,sha(b),'expected static schema description only')
    for i,l in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if re.search(r'(?i)HANDED|CHECK_20|PRELABEL_|REVIEW_PRE06|receipt|manifest|administrative|release\.json|json\.dump|MADE\.json|DESIGN\.json|\.folders|folder/|def (generate|issue|bind|admin|build|receipt|emit|observe|scope|review)|record_hash',l):
            if not re.search('private|restricted|stdout|stderr|sealed',l,re.I):say(file.name,i,clean(l)[:230])
for key in ('C1730','C1731','C1732','C1733','C1734','C1735','C304','C305','C306','C327','C328','C317','C318'):
    which=z if key.startswith('C17') else q
    if key in which:
        f,h=which[key]
        say('meta source ref',key, f.name)
ck('after',sha(src.read_bytes()),sys.argv[1])
