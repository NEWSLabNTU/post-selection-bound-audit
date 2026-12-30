"""28K NM. Only listed PC inputs and the active skill files."""
from pathlib import Path
import hashlib,sys
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3700": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_TO_EXECUTION_28K.md",
  "68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433"
 ],
 "C3701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_TO_EXECUTION_28K.txt",
  "ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446"
 ],
 "C3710": [
  "cl1332_mtr_nuplan_118/aux_nm_28j/HANDOFF_NM_28J.md",
  "d6f334a286b180d2d0b50cc809ea6928dca0919c50b6a72a03c45df7daea71cf"
 ],
 "C3711": [
  "cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_HANDOFF_NM_28J.txt",
  "50e971e27807193ad5fcbb0e87bc9def516df3b8906970b293958a02901ade5d"
 ],
 "C3712": [
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/HANDOFF_NM10_PARENT_28J.md",
  "b1a36d8b2cc73c1f60f3aa51d02ae2f9ffccff5e394830c99d7b84d186d18556"
 ],
 "C3713": [
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/CLAIMS_HANDOFF_NM10_PARENT_28J.txt",
  "b07888f7cab3a47c277d474ac72aa49267d2936ebcf260b925e2994e3fbcd05c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "Core": [
  "C:/Users/12254/.codex/skills/research-core/SKILL.md",
  "2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
 ],
 "Analysis": [
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md",
  "c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/step0_k_r2.txt').open('x',encoding='utf-8') as out:
    def eq(k,a,b):
        print(k,'observed',a,'expected',b,file=out,flush=True)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        f=T/path
        eq(k+' exists',f.is_file(),True)
        b=f.read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=read(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        read(d)
    pair('C3700','C3701')
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    for k in ('C27','C1800','Core','Analysis'):read(k)
    pair('C3710','C3711')
    pair('C3712','C3713')
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    print('28K NM. Six files in three pairs, release, v4 and skills. No nested targets.',file=out)
print('28K NM step zero complete')
