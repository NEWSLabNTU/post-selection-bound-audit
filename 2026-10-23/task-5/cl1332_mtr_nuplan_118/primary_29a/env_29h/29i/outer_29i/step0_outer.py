"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C5700": [
  "cl_mainline_coord_resume_20261226/takeover/NEXT_RUNTIME_PRIMARY_29I.md",
  "d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96"
 ],
 "C5701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NEXT_RUNTIME_PRIMARY_29I.txt",
  "b6892363d3d72a8c12b93ac5d68296b3fcce51341115511f897504a50ec3f72b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5702": [
  "cl_mainline_coord_resume_20261226/takeover/records/accept_late29i.txt",
  "d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C4063": [
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "C4200": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "C4222": [
  "cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md",
  "28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180"
 ],
 "C4310": [
  "cl_mainline_coord_resume_20261226/takeover/NEXT_PRIMARY_29I.md",
  "e4cdc053d492daef8f03737f259643afdd72de0c5ba9da80adb9bf5ce7eeff31"
 ],
 "C4416": [
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
  "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
 ],
 "C4437": [
  "cl_mainline_coord_resume_20261226/takeover/bind_admin29i.py",
  "198900dddc8372a874fa39401ce412fc7a814904437997a73784365b34254d65"
 ],
 "C4438": [
  "cl_mainline_coord_resume_20261226/takeover/records/bind_admin29i.txt",
  "ccfe6a630607f4dc2787e9b465bc03013f94d0485e60e867337276109845085d"
 ],
 "C4460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_COMPONENTS_29I.md",
  "a0027dae60e89beec915b34fc56154e6f505df6ce7c181379ecf8a2c5611a135"
 ],
 "C4461": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt",
  "591937afcb76817e0c7f0c6b0ce799fd132aec7c0ae6a259c80680844f9495e6"
 ],
 "C4476": [
  "cl_mainline_coord_resume_20261226/takeover/accept_late29i.py",
  "1441ce7f31c13fa76e9ccb47556fdd29da8361e0c07c77729be9e10f02012fb1"
 ],
 "C4477": [
  "cl_mainline_coord_resume_20261226/takeover/records/accept_late29i.txt",
  "d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21"
 ],
 "C4494": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
  "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_outer.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C5700','C5701')
    me()
    rows=[q.split(' | ') for q in order if re.match('^C[0-9]+ [|] ',q)]
    ids=set(re.findall(r'\[(C\d+)\]','\n'.join(order[:5])))
    eq('common and item one',sorted(ids),sorted([k for k in pins if not k.startswith('C57')]))
    eq('dispatch references count',len(rows),29)
    eq('scope matches',len([r for r in rows if r[0] in ids]),len(ids))
    for k,kind,path,pin in rows:
        if k not in ids:continue
        eq('reference '+k,(kind,path[3:].replace('\\','/'),pin),('sha',*pins[k]))
        raw(k)
    eq('owner binding',pins['C4477'],pins['C5702'])
    pair('C4460','C4461')
    for n,line in enumerate(lines('C4477'),1):
        if re.search(r'(?i)(12773|12774|evo|home|floor|disks|sources|measure|external|[0-9]+ bytes|ACCEPTED_CHECK)',line):
            log('coordination',n,line[:210])
    eq('limits',all(x in order[3] for x in ('不得接站','不重复原验收')) and all(x in order[4] for x in ('不列目录','不在站端调用业务或导入包','不能用单次环境观察自签','临发另测')),True)
    log('PC only, first item and common references; other assignments excluded')
    me()
    log('RESULT: PASS')
print('P06 software sources step 0, PC only')
