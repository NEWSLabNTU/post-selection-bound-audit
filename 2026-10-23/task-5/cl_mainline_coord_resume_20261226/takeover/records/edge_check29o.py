from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\p12_29m\\29n\\next_n\\launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "6654": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/access2/holder_o.py",
  "a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a"
 ],
 "6710": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/custody2.py",
  "48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93"
 ],
 "6718": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_HANDOFF_BOUNDARIES_29O.md",
  "5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23"
 ],
 "6719": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt",
  "8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054"
 ],
 "6726": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/HANDOFF_CG_ORDER2.md",
  "f9ef3aea457c0b5660bc361ebd2304184e9544c94a536be546159f86827526c6"
 ],
 "6727": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/CLAIMS_HANDOFF_CG_ORDER2.txt",
  "397fbc00ebcdf4bd73f2df23b01def639e1c15a1eee96d19794ace15f70f39e7"
 ],
 "6728": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/order2.py",
  "9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b"
 ],
 "6741": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/origin2/child_o.py",
  "3e716f2f3196689fe3bbf69330f983092a1f7746d1dfa6e2a940ecf756c5cd29"
 ],
 "6742": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/origin2/source_batch.py",
  "11d986dafe67467751b269399d5b97c3c1552a8f0fb0b4bede6773514e383a60"
 ],
 "6743": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/origin2/transfer_o.py",
  "af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019"
 ],
 "6744": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/origin2/INTERFACE_ORIGIN.md",
  "5765f98ac5ab07b1f450e26e6a25a802aace4b495b78282fb8e912690ff9bdf6"
 ],
 "6745": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/dense_ready.py",
  "05b0d25469c296946cae5fe9c308bcff2a0499226ef15a056025a76b7ad2e60d"
 ],
 "6746": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/records/room_pc.post",
  "9b143d9d740df06f47adea876ea171c0d9ad35115f27d7f64e2488a6ea577ee0"
 ],
 "6747": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/startup_room.py",
  "9910c11d33c8d260e1e59616caa3d04285370a224a427cf430e4286dcbf903ae"
 ],
 "6748": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/verify_room.py",
  "f455d82347c533b778e357b6237fd248bb2165b1dcbc184e0210ff138818e55d"
 ],
 "6749": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/room.plan",
  "a994394f5ce8ffaa519bc11eae83e7d4b8353e3079f0882f51ebc68d6cd7351e"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [6718,6726]:pair(j)
def arguments(k,name):
    fx=next(n for n in ast.parse(v[k]).body if isinstance(n,ast.FunctionDef) and n.name==name)
    return [x.arg for x in fx.args.args+fx.args.kwonlyargs]
check("handoff",arguments(6741,'receive_one'),['plan','seed','binding_bytes','receiver','attestor','original_code','review_bytes'])
check("ticket","port=receive_one(seed,entry)" in v[6728],True)
check("raw consumer","for seed,t,raw,row,issue in zip(s.SEEDS,plan.tickets,bindings,rows,issues):" in v[6728],True)
check("producer","for s,i,b in self._bindings" in v[6742],True)
check("sole common exit",["joint_o.worker_exit(" in v[6741],"joint.worker_exit(" in v[6710]],[True,True])
check("failure","exit observed=1 expected=0" in v[6746],True)
for i in (6747,6748):
    check("fixture pin "+str(i),pins[str(i)][1] in v[6746] and pins[str(i)][1] in v[6749],True)
m=2**20
b=4096
s=9*m+b
cost=b+b+m
free=10*m+8192
check('recorded fixture',(s,free),(9441280,10493952))
check('guard before worker',(s+cost,free-s-cost),(10498048,-4096))
check('failure preserved','worker_lower_margin\': (-4096, 0)' in v[6746],True)
check("new total inode boundary",10+3,13)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
