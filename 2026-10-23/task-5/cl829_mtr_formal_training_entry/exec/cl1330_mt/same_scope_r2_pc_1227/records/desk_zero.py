from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
doc,h=["cl_mainline_coord_resume_20261226\\takeover\\INVENTORY_S_CG_FIRST_DESK_20261227.md","020e9e1a0ce3ab63333e15721e7268a18ed40e232324f068859c38e7bbf3b7ee"]
p,c=["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_INVENTORY_S_CG_FIRST_DESK_20261227.txt","b437687f50e82565c23986ce218387e82cd925b811fd544e39238bcd4230152b"]
ck('adjacent',(root/p).is_file(),True)
b=(root/p).read_bytes()
ck(p,sha(b),c)
l=b.decode('utf-8-sig').splitlines()
ck('end',l[-1],'RESULT: PASS')
ck('bound',l[1],'draft sha256 after fill: '+h)
b=(root/doc).read_bytes()
ck(doc,sha(b),h)
for i,line in enumerate(b.decode('utf-8-sig').splitlines(),1):
    if re.match(r'C127[0-4] \| sha \| T5\\',line):
        k,kind,file,pin=line.split(' | ')
        ck(k+' '+file,sha((root/file[3:]).read_bytes()),pin)
    elif ' | sha | ' not in line:say(i,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
