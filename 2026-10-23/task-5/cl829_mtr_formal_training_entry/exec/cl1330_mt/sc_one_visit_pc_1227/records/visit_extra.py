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
p,h=["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"]
b=(root/p).read_bytes()
ck('release',sha(b),h)
d=json.loads(b)['code']
say('release format',type(d),str(d)[:240])
for k,p in {"C1613":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\prelabel41.py","C1614":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\ledger41.py","C1615":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\parent41.py"}.items():
    b=(root/p).read_bytes()
    say('SOURCE',k,sha(b))
    ck('signed code '+k,sha(b) in str(d) and Path(p).name in str(d),True)
    if k=='C1613':lr=(116,120)
    if k=='C1614':lr=(148,179)
    if k=='C1615':lr=(104,108)
    for i,l in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if lr[0]<=i<=lr[1]:say(k,i,l)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
