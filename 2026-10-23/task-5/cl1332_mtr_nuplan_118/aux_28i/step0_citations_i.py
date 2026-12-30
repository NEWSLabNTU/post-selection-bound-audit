"""Scope: second correction, seven bound documents. No follow of nested references."""
from pathlib import Path
import hashlib,sys
W=Path(__file__).resolve().parent
T=W.parents[1]
P={
 "C3200": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_28I_CITATIONS_ONLY.md",
  "611f5782336294b54941cc6f7b8ea7cce982d8dcf1ff33e5ad7dadbd21d04693"
 ],
 "C3201": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_28I_CITATIONS_ONLY.txt",
  "0d3021432699dc0a3e85ee2ca7abc6d5f3a31ef2bf562a852070d8055abc71ab"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C3111": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_28I.md",
  "545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7"
 ],
 "C3112": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_28I.txt",
  "6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c"
 ],
 "C3202": [
  "cl1332_mtr_nuplan_118/aux_28i/PLAN_NM10_28I.md",
  "354d5ed58930e307352fee08fafc5b6d12f0eae6ae8d41f44024bf8c2ae8485c"
 ],
 "C3203": [
  "cl1332_mtr_nuplan_118/aux_28i/CLAIMS_PLAN_NM10_28I.txt",
  "642c7e9208e3deae7311c6d81fc0c4756ae35b3430c0fb3a80f407278863aa17"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_citations_i.txt').open('x',encoding='utf-8') as out:
    def eq(k,x,y):
        print(k,'observed',x,'expected',y,file=out,flush=True)
        if x!=y:raise SystemExit(k)
    def read(k):
        name,h=P[k]
        f=T/name
        eq(k+' exists',f.is_file(),True)
        b=f.read_bytes()
        eq(k+' '+name,sha(b),h)
        return b.decode('utf-8-sig').splitlines()
    def pair(k,r,expected='RESULT: PASS'):
        receipt=read(r)
        eq(r+' last',receipt[-1],expected)
        eq(r+' filled',[s for s in receipt if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+P[k][1]])
        return read(k),receipt
    d,c=pair('C3200','C3201')
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    read('C1800')
    pair('C3111','C3112')
    old,f=pair('C3202','C3203','RESULT: REFUSE')
    eq('first flag',[x for x in f if x.startswith('line 13:')],['line 13: expectation without claim tag: '+old[12]])
    eq('flags',[x for x in f if x.startswith('flags:')],['flags: 1'])
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    print("Scope only: seven PC documents. Original refusal retained.",file=out)
print("PC citations-only step zero complete")
