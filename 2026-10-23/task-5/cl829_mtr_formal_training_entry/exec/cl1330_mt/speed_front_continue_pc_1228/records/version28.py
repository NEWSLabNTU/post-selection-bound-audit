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

import difflib
old=c['C3009'][0]
b=old.read_bytes()
ck('archived plan',sha(b),c['C3009'][1])
def only(code):
    lines=[t for t in b.decode('utf8').splitlines() if t.startswith(code+' | sha | ')]
    ck('unique '+code,len(lines),1)
    return lines[0].split(' | ')[2:]
lines=(tc/(cont+'.md')).read_text(encoding='utf8').splitlines()
use=lines[9].replace('[C3010][C3008]','[C1211][C3014]')
ck('copy meaning',use.split(' [')[0],lines[9].split(' [')[0])
ck('purpose evidence',only('C1211')[1],c['C3010'][1])
hist=c['C3010'][0].read_text(encoding='utf-8-sig').splitlines()
ck('historic role',hist[27].startswith('SUPERSEDED-OK ssh_log.py'),True)
ck('source and pin',only('C3014'),hist[99].split(' | ')[2:])
ck('sibling designated elsewhere','[C921]' in hist[27] and 'ssh_log_cl447_s15.py' in hist[100],True)
plan=b.decode('utf8').splitlines(keepends=True)
ck('insert between complete lines',plan[5].strip(),'')
arr=plan[:5]+[use+'\n']+plan[5:]
text=''.join(arr).encode()
ck('reconstituted original',sha(''.join(arr[:5]+arr[6:]).encode()),sha(b))
ck('all 35 ordered bindings identical',[l for l in arr if ' | sha | ' in l],
   [l for l in plan if ' | sha | ' in l])
ck('count',sum(' | sha | ' in l for l in arr),35)
def write(f,raw):
    with f.open('xb') as dst:
        ck('new only '+f.name,dst.write(raw),len(raw))
    ck('reread '+f.name,sha(f.read_bytes()),sha(raw))
for key,name in [('C3008','front28.py'),('C3009','records/check_front28.py'),('C3010','records/emitter28.py'),
                 ('C3011','records/fixture28.py'),('C3012','records/document28.py')]:
    oldfile=orig/name
    ref,h=only(key)
    ck('source '+key,root/ref[3:],oldfile)
    raw=oldfile.read_bytes()
    ck('byte exact '+name,sha(raw),h)
    write(home/name,raw)
write(rec/'plan_delta28.diff',''.join(difflib.unified_diff(plan,arr,fromfile='speed_front_pc_1228/PLAN_FRONT_28.md',
      tofile='speed_front_continue_pc_1228/PLAN_FRONT_28.md',n=2)).encode())
write(home/old.name,text)
ck('after',sha(src.read_bytes()),sys.argv[1])
