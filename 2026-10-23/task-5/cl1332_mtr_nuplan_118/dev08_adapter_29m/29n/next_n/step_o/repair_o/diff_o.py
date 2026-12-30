"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[5]
pins={
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "C6139": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/capacity_29n.sh",
  "1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad"
 ],
 "C6196": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "C6330": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "C6331": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ],
 "C6366": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
  "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
 ],
 "C6374": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/PLAN_CAPACITY_O.md",
  "b3666d58c7e638e5e35c66a1610eef60a08ac0f42e9266d77ca3de72e5539dff"
 ],
 "C6375": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/CLAIMS_PLAN_CAPACITY_O.txt",
  "9f291a5d30791ca49a5baaca5efe0df845794ab7db05356fde7bf883a888c177"
 ],
 "C6376": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/accept_capacity_o.py",
  "989c6d18dfd1829471616503a13c216162b271c2fd7198b3f4416e333b3088ac"
 ],
 "C6377": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/accept_capacity_o.txt",
  "d2bad339317dc0c45f0fbd28358f3d3a661f0bd5cfba0b3b7d1ff6fe473bee35"
 ],
 "C6378": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/diag_capacity_quotes.txt",
  "f190106d1e42c6c1277cbaf50d273fef66b0cbc2d0d66cb19b240621febfacc2"
 ],
 "C8470": [
  "cl_mainline_coord_resume_20261226/takeover/P12_PREP_ENGINEERING_REPAIR_29O.md",
  "59cbb7ea4c65c32dbeb72277a67927c1eab0f8d1196f8322c00c008ff3438665"
 ],
 "C8471": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_PREP_ENGINEERING_REPAIR_29O.txt",
  "35985075954287258c30e75e9d3aafb0d2feb3d8dd510ab2ec0f79d59130a6e0"
 ],
 "C8474": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/REASON_O.txt",
  "77c34522d2d8f60290bb0365301c3dd232137bb85659cd35492315051aca1a9e"
 ],
 "C8475": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/accept_capacity_o.py",
  "ec5225f226dec8772b42501223b5c4385a89ac819847bb3e0cc093d33f21b059"
 ],
 "C8476": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/PLAN_CAPACITY_O.md",
  "fd5d63ee4ee9ecd01143a951c89f98a3c1f2506d47583634f52afc95e3a9bf1c"
 ],
 "C8477": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/CLAIMS_PLAN_CAPACITY_O.txt",
  "e2463073ce44c698baf645eb3895702937a20f1cf27b38997bf7fbed4eb0bc42"
 ],
 "C8407": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/diff_o.txt').open('x',encoding='utf-8') as out:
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
    import difflib
    pair('C8470','C8471')
    pair('C6330','C6331')
    pair('C6374','C6375')
    pair('C8476','C8477')
    b={k:raw(k) for k in pins}
    x=b['C6376'].decode().splitlines(True)
    y=b['C8475'].decode().splitlines(True)
    for a,c in [('C6376','C8475'),('C6374','C8476')]:
        diff=''.join(difflib.unified_diff(b[a].decode().splitlines(True),b[c].decode().splitlines(True),pins[a][0],pins[c][0]))
        path=W/'records'/(c+'.diff')
        with path.open('xb') as f:f.write(diff.encode('utf8'))
        eq(c+' diff',sha(path.read_bytes()),sha(diff.encode('utf8')))
    eq('script line 110',x[109].rstrip(),"        yes('A.byte form',(b'\\r' in req,src.count(\"'\"),src.endswith(\"'\\n\")),(False,2,True))")
    eq('location count',x.count('T=W.parents[4]\n'),1)
    x[x.index('T=W.parents[4]\n')]='T=W.parents[5]\n'
    x[109]="        positions=[(i,j) for i,row in enumerate(req.splitlines(),1) for j,c in enumerate(row,1) if c==39]\n        argument=b'\\n'.join(req.splitlines()[6:]).split(b' -IBS -c ',1)[1]\n        boundaries=[i for i,c in enumerate(argument) if c==39]\n        yes('A.byte form',(b'\\r' in req,positions,src.endswith(\"'\\n\"),boundaries),\n            (False,[(5,29),(5,30),(7,89),(167,49)],True,[0,len(argument)-1]))\n"
    eq('complete revised bytes',sha(''.join(y).encode()),sha(''.join(x).encode()))
    def plan(k):return [l for l in b[k].decode('utf8').splitlines() if len(l)>1 and l[0] in 'ABCDE' and l[1]=='　']
    a,c=plan('C6374'),plan('C8476')
    eq('five properties',[v[0] for v in c],list('ABCDE'))
    for i,(old,new) in enumerate(zip(a,c)):
        goal=old.replace(pins['C6376'][1],pins['C8475'][1]).replace('C8408','C8475')
        if i==0:
            goal=goal.replace('原前缀完整通过，','原前缀完整通过，A.byte form 要求无回车、引号接末换行，全文仅第 5 行第 29、30 列和第 7 行第 89 列、第 167 行第 49 列为引号，前一对为原禁卡空串，解释器程序参数仅首末边界有一对，单移一处必拒 [C8456][C8457][C8458][C8480]。')
        eq('plan '+old[0],new,goal)
    me()
    log('RESULT: PASS')
