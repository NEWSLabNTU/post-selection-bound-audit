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

# Source excerpts only for the coordinator's layout note. No import or test.
base=mt/'first_read_two_kept'/'code'
for path,spans,expected in (
        (base/'common41.py',((85,86),),"afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"),
        (base/'seed41.py',((164,185),),None),
        (base/'store41.py',((81,88),(201,205),(218,231)),None),
        (home/'join27.py',((122,138),(216,225)),"ced961086992e4bfd9d5887b623d532d075e183f16beab7b97577035e1d37e13"),
        (rec/'check_join.py',((74,94),),"51ca82b463aea7df246927bb53e6ce2b367f68306febc5256dff303e4dc94e97"),
        (home/'HANDOFF_JOIN_PC.md',(),"43043ba697bbb352b284364df2f3c6b790540ffd32b7861136eaa2ccae69ad4c")):
    raw=path.read_bytes()
    if expected is None:say('named source',path,'observed',sha(raw),'expected','no digest supplied in routing message')
    else:ck(str(path),sha(raw),expected)
    lines=raw.decode('utf-8-sig').splitlines()
    for a,b in spans:
        for i in range(a,b+1):
            say(i,lines[i-1])
ck('after',sha(src.read_bytes()),sys.argv[1])
