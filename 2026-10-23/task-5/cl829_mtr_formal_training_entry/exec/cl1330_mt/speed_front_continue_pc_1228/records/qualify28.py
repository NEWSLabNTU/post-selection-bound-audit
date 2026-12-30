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
            for l in lines if re.match(r'^C\d+ \| (?:sha|exec) \| T5',l)}
q=links(p['C350'][0]);z=links(r['C2703'][0])

w=links(q['C11'][0])

d0=mt/'first_read_pre06'
for folder in [d0,d0/'records',d0/'rehearsal']:
    for pattern in ('*fetch*.sh','*fetch*.py','*unpack*.py','*audit*.py','*manifest*.py','*index*.py','*admin*.py','*paper*.py','*receipt*.py'):
        for f in folder.glob(pattern):say('single-level administrative software title',folder.name,pattern,f.name)
for f in [d0/'records/held59.py',d0/'records/unpack56.py',d0/'records/show_review.py',d0/'records/show_review2.py',
          d0/'records/show_review3.py',d0/'records/extract57.py',d0/'records/said62.py',
          mt/'run1_1226_pc/records/s06end_readback.py',mt/'run1_1226_pc/records/s06close.py']:
    raw=f.read_bytes();say('schema',f.name,sha(raw),'expected descriptive PC software only')
    for i,l in enumerate(raw.decode('utf-8-sig').splitlines(),1):
        if re.search(r'CHECK_|HANDED|__root|sums|sha256|readback|REVIEW_PRE06|admin|s06end_fields.json|\.jsonl|p\.name|def endrow|CLOCK_AT_APPEND|printed|findings',l):
            say(f.name,i,clean(l)[:440])
for tag,rx in [('C17','held.append|held.extend|HELD |[.]append.*held|print[(]'),
               ('C690','unannotated|unresolved|self[.]state[(]|closed=|differs=|no result|acceptance[(]|handed='),
               ('C18','def handed|^[ ]+out.item12=|failure=type|record_error=type|unrecorded\\[name\\]|^    return dict\\(seed=out.seed|no value of any result'),
               ('C691','self.log\\(dict|the administrative record|folder=self|stage_')]:
    v=admin(p,tag)
    for i,l in enumerate(v,1):
        if re.search(rx,l):say(tag,i,clean(l)[:340])
x=admin(q,'C74')
for i,l in enumerate(x,1):
    if re.search(r'HANDED|administrative|off.grid|anomal|handed_sha256|end row|receipts|watcher',l,re.I) and ' | sha | ' not in l:
        say('manual',i,clean(l)[:430])
ck('after',sha(src.read_bytes()),sys.argv[1])
