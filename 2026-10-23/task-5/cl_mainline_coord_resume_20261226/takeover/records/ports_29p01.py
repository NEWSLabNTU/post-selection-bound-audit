from pathlib import Path
from hashlib import sha256
import sys,json,re
def sha(x):return sha256(x).hexdigest()
def check(key,value,ref):
    print(key,'observed',value,'expected',ref,flush=True)
    if type(value)!=type(ref) or value!=ref:raise SystemExit(1)
def self_check():check('self',sha(Path(__file__).read_bytes()),sys.argv[1])
self_check()
pins={
 "PRIMARY_CONTACT_29P_ok": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md",
  "dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"
 ],
 "PRIMARY_CONTACT_29P_ok_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt",
  "1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"
 ],
 "PRIMARY_HANDOFF_BOUNDARIES_29O": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md",
  "5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23"
 ],
 "PRIMARY_HANDOFF_BOUNDARIES_29O_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt",
  "8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054"
 ],
 "PRIMARY_LANDING_PORT_29O": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_LANDING_PORT_29O.md",
  "e05909e8759366dbe0ce07905695242b4da26950921ca11a80ec93a71226db6f"
 ],
 "PRIMARY_LANDING_PORT_29O_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_LANDING_PORT_29O.txt",
  "47c183e670a46a58fadd64a25cf0156cd554f4673e1ffa50b6c4a026749384ad"
 ],
 "d2": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/HANDOFF_DT_JUNCTION_29O.md",
  "9d5aa5a028fbcedf2f7a1f1c7d4658450aa3cd0a26f34ea8efd360939f2504cb"
 ],
 "d2_r": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/CLAIMS_HANDOFF_DT_JUNCTION_29O.txt",
  "0247cd18236c9146fc55da576f7a5bee3afb65143b0be96d944489f65b86544a"
 ],
 "dtEnd": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/held_exit.py",
  "d1a4dac071d1f58b8e204eef25faff0e671a536bcc9c7a4c9b4624a50b7a630d"
 ],
 "dtFit": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/junction_o/fit_junction.py",
  "184a66d38dc1a09debd706f4c3963c54a681be95fade2e70a4b4722d91c0b548"
 ],
 "P12_BUDGET_29N": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "P12_BUDGET_29N_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ],
 "P12_PRIVATE_CONTROL_READY_29O": [
  "cl_mainline_coord_resume_20261226/takeover/P12_PRIVATE_CONTROL_READY_29O.md",
  "2671b80d67d47afe6bd5e5c4cb4b59d8f718ad99d54d5a11cdb08cdd67cdb283"
 ],
 "P12_PRIVATE_CONTROL_READY_29O_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_PRIVATE_CONTROL_READY_29O.txt",
  "b9ae3bef7ddb447f5241d7b1c225efab0b9073738e8fc481a9f612f87e5ffd6d"
 ],
 "nport": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/OBSERVER_PORT_P.txt",
  "6863a6f68fcd58e937277eee7f51d65d626a14c99d216d2f729a0e77fa573c89"
 ],
 "n2": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/HANDOFF_ND_29P.md",
  "5a89d14c6f64261ac60ca32caacbd5ae441cabc55b1b832c1295e4cf2e87aa45"
 ],
 "n2reject": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/CLAIMS_HANDOFF_ND_29P.txt",
  "30be26ead5e83ddbeb8e8ea3e1b51bf6210c1985e7403e3acb8391075298dc28"
 ],
 "mp": [
  "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt",
  "9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312"
 ],
 "ma": [
  "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh",
  "8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104"
 ],
 "mb": [
  "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py",
  "339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c"
 ],
 "mc": [
  "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt",
  "1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b"
 ],
 "md": [
  "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/build.py",
  "15d6800e78fbeafe3c4b032ee777310f5de84deeff8a619415e294bd715eb6b4"
 ],
 "me": [
  "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/build.txt",
  "90917726692aeaddef07fcf40d9b2facc6a8cfa0660127e196940f89f657eb67"
 ],
 "mf": [
  "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/test.py",
  "5f0fba71a87241dd44b96b04b8b3d3026ee3b93abdc222ec8e87616ef3fb6274"
 ],
 "P06_CURRENT_BASE_AND_P12_MEASURE_29O": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "P06_CURRENT_BASE_AND_P12_MEASURE_29O_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check(k,sha(data),h)
    v[k]=data.decode('utf-8-sig').replace('\r\n','\n')
    if k.endswith('_r'):
        lines=v[k].strip().splitlines()
        check('filled '+k,lines[1],'draft sha256 after fill: '+pins[k[:-2]][1])
        check('pass '+k,lines[-1],'RESULT: PASS')
check('measurement verdict',v['mc'].strip().splitlines()[-1],'OK only synthetic transport, 2 accepted, 10 rejected')
for k in ('ma','mb','mf'): check('plan '+k,pins[k][1] in v['mp'],True)
check('ND first refusal',v['n2reject'].strip().splitlines()[-1],'RESULT: REFUSE')
check('ND reason lines',[x.split(':')[0] for x in v['n2reject'].splitlines() if 'expectation without claim' in x],['line 18','line 20'])
for txt in ('held_exit.after_wait','k.check_and_render','control-supervise','P12_DT_29O_AUDIT01'):
    check(txt,txt in v['d2'],True)

self_check()
print("ACCEPTED_CHECK",len(pins))
