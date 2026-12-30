"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/P06_OUTER_ORDER_29I.md",
  "7cfded00510ae8edce235ebfdca58972e82fa3cae1bf9c4d71e17db6d642cf09"
 ],
 "C5801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_OUTER_ORDER_29I.txt",
  "c61324a8b501e206a2e79d3b437499f824d564178c318f9227e82d3126cf985e"
 ],
 "C5802": [
  "cl_mainline_coord_resume_20261226/takeover/static_outer_29i.py",
  "4ba347dcf788a625c8e3dd6ee5fba052990888ef1b9c2c639c877d644e687786"
 ],
 "C5803": [
  "cl_mainline_coord_resume_20261226/takeover/records/static_outer_29i.txt",
  "563d65a3cf3f8c2a1ef76aebd4a1dbf4525e76f6c99521d26c7d1cad6767a4f1"
 ],
 "C5708": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/PLAN_OUTER_29I.md",
  "6e2cdf42c492f03f587e8a5e75d7a12661e59717719475badcbb85558d05106a"
 ],
 "C5709": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_PLAN_OUTER_29I.txt",
  "fb08acd2048fac61050631dcacba10e1ee94a1faaf78a23fa36b253c315250de"
 ],
 "C5710": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/accept_outer.txt",
  "465ad2a8db2e148c5e726d87884945a74c4cd20e3d9b500c1a547b47b086cd20"
 ],
 "C5700": [
  "cl_mainline_coord_resume_20261226/takeover/NEXT_RUNTIME_PRIMARY_29I.md",
  "d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96"
 ],
 "C5701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NEXT_RUNTIME_PRIMARY_29I.txt",
  "b6892363d3d72a8c12b93ac5d68296b3fcce51341115511f897504a50ec3f72b"
 ],
 "C5704": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/step0_outer.txt",
  "77710b277f298f9cb93453ddb348fd94e3f51b6ef1f17382896ace9e373c95be"
 ],
 "C5705": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/P06_OUTER_29I.sh",
  "ecac1d6bb6e00bc26b57cc259d5232e9f2d541f8fdccb12f31eeb6085da8539a"
 ],
 "C5706": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/receive_outer.py",
  "8b0f3879a437c52111953e6dc3da3ea955f5ddf8b38f65aaa5dbaa51ab00ab1f"
 ],
 "C5707": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/accept_outer.py",
  "48044d394e3a10b553402fa93fa5fb000c7bc2cca3834edd9c4320450e34c6e3"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_order_outer.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C5800','C5801')
    me()
    import datetime
    log('order lines')
    for i,t in enumerate(order,1):log(i,t)
    pair('C5708','C5709')
    for k in ['C1800','C4038','C5705','C5706','C5707','C5802','C4607','C3895']:raw(k)
    for k in ['C5803','C5710']:
        src=lines(k)
        log(k,'first and last',src[0],src[-1])
    log('Taipei',datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat())
    me()
    log('RESULT: PASS')
print('P06 order receipt and pins only')
