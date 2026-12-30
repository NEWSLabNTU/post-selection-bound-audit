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

for k,inds in [('C17',[(1,18),(45,62),(712,758)]),('C690',[(127,134),(182,191),(331,336)]),
               ('C691',[(81,89),(190,231)]),('C331',[(1,11),(67,91)]),('C401',[(148,177)])]:
    lines=admin(p,k)
    for a,b in inds:
        for i in range(a,min(b,len(lines))+1):say(k,i,clean(lines[i-1])[:320])
    if k=='C17':
        for i,x in enumerate(lines,1):
            if re.search(r'\bprint\(|\.write\(|HELD ',x):say('PRINT',i,clean(x))
lines=admin(p,'C18')
for i,l in enumerate(lines,1):
    if l.startswith('def handed('):
        for n in range(i,i+17):say('C18',n,clean(lines[n-1]))
for k in ['C350','C1200','C1211']:
    lines=admin(p,k)
    for i,l in enumerate(lines,1):
        if l.startswith(chr(96)*3+'claims') or l.startswith(chr(96)*3+'access'):break
        if re.search(r'受理|行政|交接|前核|签发|凭据|验收|合并|程序',l) and not re.search('private|restricted|sealed|^python ',l,re.I):
            say(k,i,clean(l)[:400])
    for i,l in enumerate(lines,1):
        if re.match(r'^C\d+ \| sha \| ',l) and re.search(r'(?i)(ADMIN|DELIVERY|RECEIPT|HANDOFF|REVIEW_PRE06|RELEASE|CHECK_2026|HANDED_|BINDING)',l.split(' | ')[2]):
            say(k,'admin ref',i,l.split(' | ')[0],Path(l.split(' | ')[2]).name)
for sub in ['first_read_pre06','first_read_two_kept','run1_1226_pc','pc_status_1228','sc_one_visit_pc_1227']:
    pat=r'^(?:CLAIMS_)?(?:ADMIN|DELIVERY|RECEIPT|HANDOFF|REPORT_|PLAN_|BIND|ISSUE|REVIEW_).*\.md$'
    say('local own administrative titles only, single level',sub,pat)
    if (mt/sub).is_dir():
        for path in (mt/sub).glob('*.md'):
            if re.search(pat,path.name) and not re.search('private|sealed|label|held|truth|restricted',path.name,re.I):
                say(sub,path.name)
v=(rec/'check_front28.txt').read_text(encoding='utf8').splitlines()
ck('raw synthetic first',sha((rec/'check_front28.txt').read_bytes()),'9151a8f6a76c1cec3340348f7b2f2c56f27d5c4c0428e5313b94608e016d0bc3')
say('FIRST',len(v),'comparisons',sum(' observed ' in l and ' expected ' in l for l in v))
for i,l in enumerate(v,1):
    if any(q in l for q in [' decision observed','unchanged objects',' actual ports observed','adoption observed',
       'physical count observed','only intended review negative','one approval and no formal','RESULT: PASS']):
        say('first',i,clean(l))
ck('after',sha(src.read_bytes()),sys.argv[1])
