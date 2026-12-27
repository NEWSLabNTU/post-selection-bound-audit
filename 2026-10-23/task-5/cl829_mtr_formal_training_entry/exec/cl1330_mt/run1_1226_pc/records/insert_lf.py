from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
f=root/'cl_mainline_coord_resume_20261226/takeover/SUPPLEMENT_MTR_WOMD_INSTALL_LF_20261226_r2.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
ck(c,c.is_file(),True)
raw=c.read_bytes()
ck('claims',sha(raw),'72bfa6e92e2aaee1ea5862c47f373191686e90874bbcb97f29a1dacbaa7bcec7')
l=raw.decode('utf-8-sig').splitlines()
ck('last',l[-1],'RESULT: PASS')
ck('filled',[s for s in l if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: eec7977be4faa161b88a67ba87443cb2b895d70ffe8d2266b5cc86fca9a4e95a'])
b=f.read_bytes()
ck(f,sha(b),'eec7977be4faa161b88a67ba87443cb2b895d70ffe8d2266b5cc86fca9a4e95a')
for n,line in enumerate(b.decode('utf-8-sig').splitlines(),1):say(n,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
import os,difflib
refs={}
for row in b.decode().splitlines():
 a=row.split(' | ')
 if len(a)==4 and a[1] in ('sha','exec'):
    refs[a[0]]=root/a[2][3:]
    ck(a[0]+' '+str(refs[a[0]]),sha(refs[a[0]].read_bytes()),a[3])
lines=refs['C71'].read_text('utf-8-sig').splitlines()
ck('C71',lines[-1],'RESULT: PASS')
ck('C70',[x for x in lines if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(refs['C70'].read_bytes())])
dst=home/'install_once_r2.py'
for p in (rec/'install_once.txt',dst,rec/'install_once_r2.txt'):ck(str(p),os.path.lexists(p),False)
say('Local SyntaxError only; no prior send, outstanding request or withdrawal in this session. Reissued sole install slot.')
old=refs['C65'].read_bytes()
ck('boundary',old.count(b')import subprocess'),1)
ck('i',old.index(b')import subprocess')+1,1179)
new=old[:1179]+b'\n'+old[1179:]
ck('length',len(new),3656)
ck('pin',sha(new),'9560dd73555a186935e6c5a1e8c55b098dc6cf7cc895229863a97bdd52ce522a')
ck('same C77',new==refs['C77'].read_bytes(),True)
ck('inverse',new[:1179]+new[1180:]==old,True)
for s in difflib.unified_diff(old.decode().splitlines(),new.decode().splitlines(),fromfile='C65',tofile='C77',lineterm='',n=1):say(s)
compile(new,str(dst),'exec')
with dst.open('xb') as h:h.write(new)
ck(dst,sha(dst.read_bytes()),sha(new))
ck('compile',bool(compile(dst.read_bytes(),str(dst),'exec')),True)
ck('after',sha(src.read_bytes()),sys.argv[1])
