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

import difflib
old=rec/'make_held_r2.py'
new=rec/'make_held_r2_cont.py'
a=old.read_bytes()
b=new.read_bytes()
ck('old',sha(a),'f976a3ab1260f629272c4b641553d76dd23fdb4f7244664bb9719c7f7162878c')
ck('new',sha(b),'fd252e9ed6d974ac796e84754be648d926913b34ad0471993f593636e8a95cdd')
marker='后者第 14 行'.encode('utf-8')
ck('one insertion',a.count(marker),1)
ck('identical except one source line continuation',a.replace(marker,b'\\\n'+marker)==b,True)
ck('new decoded text as source unchanged',b.replace(b'\\\n',b'')==a,True)
diff=''.join(difflib.unified_diff(a.decode('utf8').splitlines(True),b.decode('utf8').splitlines(True),fromfile=old.name,tofile=new.name,n=1))
with (rec/'make_held_r2_cont.diff').open('xb') as f:f.write(diff.encode('utf8'))
say('diff SHA-256',sha(diff.encode('utf8')))
say('first output SHA-256',sha((rec/'make_held_r2_first.txt').read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
