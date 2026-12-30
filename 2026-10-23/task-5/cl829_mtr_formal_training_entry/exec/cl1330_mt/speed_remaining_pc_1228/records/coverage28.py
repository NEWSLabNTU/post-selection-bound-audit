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

from collections import defaultdict
data={}
for key in 'C560 C332 C331 C350 C28 C337 C630 C640 C505 C706 C808 C820 C721 C617 C680 C690 C691'.split():
    if key in p:data[key]=admin(p,key)
for k in ('C2722','C2723','C2724','C2725','C2726','C2730','C2741','C2743'):
    data[k]=admin(r,k)
# Existing administrative references and column definitions only. No material behind the cited files.
for i,l in enumerate(data['C332'],1):
    if re.search('CHECK_|HANDED_|PRELABEL_|EXIT_|[Pp]lanted/|[Bb]lank/',l) and ' | sha | ' in l:
        say('C332',i,l.split(' | ')[0],l.split(' | ')[2].replace('\\','/').split('/')[-1].split(' ')[0])
ck('check pin from C332 L199 in original admin request',data['C332'][198].split(' | ')[-1] in '\n'.join(data['C2723']),True)
for k,pattern in [('C2724',r'admin|role|release|input|primary|confirm|capacity|EXIT_|PRELABEL|HAND|CHECK_|latest|denied|copies|location|joint|order|pin|permit'),
                  ('C2723',r'^\s*(check=|hand=|info=|demand\(H\(check\)|print\(|return dict\(seed|folders=fs|location=|raise SystemExit)'),
                  ('C560',r'权限|核准|批准|速度|正式'),('C331',r'CHECK|HANDED|folder|stage|finish'),
                  ('C2730','result|status|missing|moved|whole|wrong|peak|revoked|repe[a]t|nonzero'),
                  ('C2741','expected missing-position|exit observed'),('C2743','stage|missing-position'),
                  ('C350','行政|补页|未批|补表|借菜单|低速|不读|资格'),
                  ('C820','位置|绑定|未证|一次'),('C706','donor|unpack|checked_rows|fallback'),('C505','choice|unpack|checked_rows|donor|matrix\\(')]:
    excerpts(k,data[k],pattern)
for k in ['C2703','C2707','C2711']:
    excerpts(k,admin(r,k),'速度|回执|移交|统计|原岗|核收|保管|借菜单')
for file,pin in [('cl1329_keyan11/b2_1226/pc_fallback_folds_1226/fallback.py','409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046'),
                  ('cl958_reviewer_tools_v6/r3/gate_all.py','9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')]:
    b=(root/file).read_bytes();ck(file,sha(b),pin)
    if file.endswith('fallback.py'):excerpts('C216',b.decode().splitlines(),'donor|mtr_fallback|choice|own|^def same_windows')
ck('after',sha(src.read_bytes()),sys.argv[1])
