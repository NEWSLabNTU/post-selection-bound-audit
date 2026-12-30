"""P06 29J. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6000": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C6001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt",
  "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
 ],
 "C6143": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/PLAN_29J.md",
  "8f44016b0d44507270abed01a02c5b9624894cf832ffa0c4934a3d64c97a508e"
 ],
 "C6144": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_PLAN_29J.txt",
  "b78f8797f6526322a24645edcd36a09258822e39989ef1c9e15531d44fb4f282"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C6021": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/accept_29j.py",
  "377b44e4ba52936118b9b4ddf22ffa59af5c4ad44a727d7a0d243732a0e902b0"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C6145": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/resume_step0.py",
  "eaf3366284f7b48b34a2a20dbf93244f29eb48116227858ff9cef3d4ac5ffef9"
 ],
 "C6146": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/records/resume_step0.txt",
  "ed3dfa2b18ec71849c6ca677d289c5dc39646486a96617bb317fef2a4c291ea4"
 ],
 "C6022": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/PLAN_29J.md",
  "969abd705467a44f14f7ee195b1dcef20c2785576f55d5f9133cc8b583e9e1a2"
 ],
 "C6023": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/CLAIMS_PLAN_29J.txt",
  "50628a4b4206b8b7e40b87d3fcd9215488d075406a97e9995edd49fe6162d5a7"
 ],
 "C6147": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/accept_29j.py",
  "377b44e4ba52936118b9b4ddf22ffa59af5c4ad44a727d7a0d243732a0e902b0"
 ],
 "C6148": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/DELTA_PLAN_29J.txt",
  "2ba177dee8309f4e4a3025636a81b16addd9c6ff136c9f23f479c3ffd28041ee"
 ],
 "C6149": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j_r2/records/ORIGIN.txt",
  "1305011004691d94c19e2a86353c25abaf91c754b9872e70f1cc0ad2873b87cb"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/diff_plan.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    new=pair('C6022','C6023')
    old=lines('C6143')
    eq('first preserved',lines('C6144')[-1],'RESULT: REFUSE')
    eq('script bytes',raw('C6147')==raw('C6021'),True)
    eq('script sha',pins['C6147'][1],pins['C6021'][1])
    eq('both drafts line count',len(new),len(old))
    pattern=r'(?<=台北 )\d{4}-\d\d-\d\d \d\d:\d\d'
    for doc in (old,new):
        eq('one time field L4',len(re.findall(pattern,doc[3])),1)
        log('fill',re.search(pattern,doc[3])[0])
        doc[3]=re.sub(pattern,'{{NOW}}',doc[3])
    changes=[n for n,(a,b) in enumerate(zip(old,new),1) if a!=b]
    eq('normalized differing lines',changes,[155])
    log('original',old[154])
    log('revision',new[154])
    eq('only C6131 line',new[154],old[154].replace(' | 20 | ',' | 21 | '))
    eq('L21','OUTER =' in lines('C4607')[20],True)
    eq('plan evidence','C6131' in ' '.join(lines('C6148')),True)
    me()
    log('RESULT: PASS')
print('Same 81 cases. Only C6131 line number changed outside automatic time.')
