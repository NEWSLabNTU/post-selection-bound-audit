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
refs={"1707":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resource_bound.py","f02f1a61e525c7deb893ad50fb2307c1a91257efe71bbc72c285d0781d1fd61e"],"1715":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\paper_PLAN_BOUND_RESOURCE_27.txt","2a826ddc8c5de1d7e02a158c9423ea775f1c385e779d57136b7773405b2c53de"],"1717":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_doc_observe.txt","60c06c7664187b87e156c330d9332983bbaf92a3155f801b9f079dec8100ef57"]}
def source(k):
    path,digest=refs[str(k)]
    b=(root/path).read_bytes()
    ck('input '+str(k),sha(b),digest)
    return b.decode('utf8')
def save(p,s):
    b=s.encode('utf8')
    with (home/p).open('xb') as g:g.write(b)
    ck('output '+p,sha((home/p).read_bytes()),sha(b))
    say('saved',p,len(b),sha(b))
import difflib
original=source(1707)
source(1715)
source(1717)
z=original.splitlines(True)
for line in [20,23]:
    z[line-1]=z[line-1].replace('PLAN_BOUND_RESOURCE_27','CPU_ENTRY_SIX_27')
new=''.join(z)
ck('changed lines',[k for k,(a,b) in enumerate(zip(original.splitlines(),new.splitlines()),1) if a!=b],[20,23])
ck('restored bytes',sha(new.replace('CPU_ENTRY_SIX_27','PLAN_BOUND_RESOURCE_27').encode()),refs['1707'][1])
save('records/verify_cpu_entry.py',new)
save('records/plan_title.diff',''.join(difflib.unified_diff(original.splitlines(True),z,fromfile='check_resource_bound.py',tofile='verify_cpu_entry.py',n=1)))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
