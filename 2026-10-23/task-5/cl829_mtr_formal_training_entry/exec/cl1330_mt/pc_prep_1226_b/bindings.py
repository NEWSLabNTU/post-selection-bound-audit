from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
d=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_PREP_AND_GATE_20261226.md'
ck('dispatch',sha(d.read_bytes()),'c59594390dea5f1ad469189b7c208c3962187fcf9f6963acf5376fe68a45939f')
refs={}
for row in d.read_text('utf-8-sig').splitlines():
 parts=row.split(' | ')
 if len(parts)==4 and parts[0] in 'C01 C02 C08 C09 C27 C36 C37 C38 C39 C41 C49 C59 C67 C73 C74'.split():
    ref,_,p,h=parts
    f=root/p[3:]
    ck(ref+':'+str(f),sha(f.read_bytes()),h)
    refs[ref]=f
ck('count',len(refs),15)
for i,j in [('C02','C01'),('C09','C08'),('C39','C38'),('C67','C36')]:
 lines=refs[i].read_text('utf-8-sig').splitlines()
 ck(i,lines[-1],'RESULT: PASS')
 ck(i,[s for s in lines if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(refs[j].read_bytes())])
for k in ['C01','C74','C73']:
 for n,s in enumerate(refs[k].read_text('utf-8-sig').splitlines(),1):
    if s.startswith(chr(96)*3+'claims'):break
    if k=='C74' and n>88 and not re.search('部署|核数|脚本|入口|分片|对照|赋值|参照|ssh|启动',s):continue
    if k=='C73' and not re.search('import|def |__main__|path|TO_BE_FILLED',s):continue
    if s:say(k,n,s)
r=json.loads(refs['C37'].read_bytes())
for k in ('root','spare_root','access_log','code_root','interpreter','run','uid','host','counts'):
 say(k,str(r[k])[:500])
say('code layout',type(r['code']),list(r['code'])[:3] if isinstance(r['code'],dict) else str(r['code'])[:200])
for k in ('inputs','tables','ledgers'):
 say('candidate field names',k,list(r[k])[:10] if isinstance(r[k],dict) else type(r[k]))
for f in mt.iterdir():
 if f.is_dir() and f.name.startswith('first_read'):say('project',f.name)
for f in [mt/'first_read_two_kept',mt/'first_read_pre06']:
 for x in f.iterdir():
    if x.is_dir() and not x.name.startswith('_'):say('folder',f.name,x.name)
ck('after',sha(src.read_bytes()),sys.argv[1])
