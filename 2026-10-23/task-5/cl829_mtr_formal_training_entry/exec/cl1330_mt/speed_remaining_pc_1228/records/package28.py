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
rr=refs('RESOLVE_PLAN_TEXT_MTR_CUSTODY_PC_20261228')
signed=["STOP_REMAINING_EDITOR_28","9a641dc9040faeb2148178dc034f64daa76de6289f67505dda185c5b508dc763","af3456e0c536983f3cf96684006c5a831649cb825ec622cf3da141b71430c098","PLAN_REMAINING_28","db40ef3b31a406a7cfa5795a9e76001450152b8d6fdaeebaffdb7189983a3155","a14859ab0b6c2c846f2e575e50a782a412f5aa0f7d47ffea41af2daf3ef2e0bc"]

for name,h,x in (signed[:3],signed[3:]):
    v=bind(home/(name+'.md'),h,home/('CLAIMS_'+name+'.txt'),x)
    if name.startswith('PLAN_'):
        import ast
        original=(rec/'plan28.py').read_bytes().decode('utf8')
        t=ast.literal_eval(ast.parse(original).body[-1].value.args[1])
        written=(home/(name+'.md')).read_bytes().split(b'\n\n'+(chr(96)*3+'claims\n').encode(),1)[0]
        ck('original governing prose',sha(written),sha(t.strip().encode('utf8')))
        for l in v:
            if ' | sha | T5' not in l: continue
            k,_,path,ref=l.split(' | ')
            ck('after '+k+' '+Path(path).name,sha((root/path[3:]).read_bytes()),ref)
f=rec/'verify_remaining28.txt'
raw=f.read_bytes();lines=raw.decode('utf8').splitlines()
ck('first output',sha(raw),'3be1b016060de4265ba9be841795a202fe8c278256aba10cdba14af8eae15177')
ck('script after',sha((rec/'verify_remaining28.py').read_bytes()),'5ae8a7167d2df9b7beba70fe8b8a76af87be30a345b1487372fe28c519cc1ae3')
ck('original status',lines[-1],'RESULT: PASS')
say('original lines',len(lines),'explicit pair lines',sum(' observed ' in l and ' expected ' in l for l in lines))
for i,l in enumerate(lines,1):
    if ' observed ' in l and ' expected ' in l:say('item',i,l.split(' observed ')[0])
    if any(x in l for x in ('true exit','result observed','identity and reference order observed','independent confirmations observed','record and source count','repeat ticket','altered real return','summary despite','interface ','manifest reads','same restricted primary','failure retained','distinct fold totals')):say('admin',i,l)
for kind in ('missing','moved','wrong','whole','revoked'):
    w=json.loads((rec/(kind+'_worker.json')).read_bytes())
    say('admin case',kind,'pc-traced-peak-bytes',w['peak'],'roles confirmed',len(w['accepted']),'read counts',len(w['items']),len(w['admin']),'projected selections',len(w['columns']),'retired calls',len(w['direct']))
for path in [rec/'lab_files',rec/'lab_custody',rec/'counterexample']:
    say('new PC-only file inventory',path.name,len([f for f in path.rglob('*') if f.is_file()]))
with (rec/'evidence28.tsv').open('x',encoding='utf8') as log:
    for f in sorted(home.rglob('*')):
        if not f.is_file() or f.name in ('evidence28.tsv',src.stem+'.txt'):continue
        print(f.relative_to(home),f.stat().st_size,sha(f.read_bytes()),sep='\t',file=log)
say('new PC evidence',sha((rec/'evidence28.tsv').read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
