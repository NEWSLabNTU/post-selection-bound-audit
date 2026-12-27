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

items=[["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_visit_before.py","c8c2857a95328d1196e3f6e0cfa7f6c108dba4219936b7b896746745fad29be2"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_visit_before.txt","4f5053a9a21cb300b06be44ceeb1120f40295d4efc56d574c4bd10b37124405f"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"]]
for i,(name,pin) in enumerate(items):
    raw=(root/name).read_bytes()
    ck(name,sha(raw),pin)
    rows=raw.decode('utf-8-sig').splitlines()
    say(name,'lines',len(rows))
    for n,line in enumerate(rows,1):
        if ((i==0 and (10<=n<=14 or 49<=n<=55)) or
            (i==1 and ('unique names' in line or n>len(rows)-4)) or
            (i==2 and 48<=n<=69)):
            say(n,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
