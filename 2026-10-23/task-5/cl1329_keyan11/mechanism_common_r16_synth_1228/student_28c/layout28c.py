from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import ast,difflib
read(R/'reason28c.txt','c630a86aa220f26931cd99b607d5ad89375c074dff2deb5a149d65eeb7328c62')
before=D/'audit28c.py'
after=D/'audit28c_e1.py'
diff=R/'audit28c_e1.diff'
read(before,'e831716019ae3dff25bcbed3bcfa9b50a50fb47eda038c85bd7edf851c577234')
old=before.read_bytes().decode('utf-8')
lines=old.splitlines(keepends=True)
for j,key in [(20,'historical='),(21,'local=')]:
    ck('name',lines[j].startswith(key),True)
    lines[j]=lines[j].replace('],[','],\n[')
new='# -*- coding: utf-8 -*-\n'+''.join(lines)
ck('AST equality without source coordinates',ast.dump(ast.parse(old))==ast.dump(ast.parse(new)),True)
ck('whitespace restoration',new.split('\n',1)[1].replace('],\n[','],[')==old,True)
for p,t in [(diff,''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=before.name,tofile=after.name))),(after,new)]:
    with p.open('xb') as fp:fp.write(t.encode('utf-8'))
    ck(p.name+' bytes',p.read_bytes()==t.encode('utf-8'),True)
    print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
