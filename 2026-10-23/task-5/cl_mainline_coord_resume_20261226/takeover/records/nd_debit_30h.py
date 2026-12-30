from pathlib import Path
from hashlib import sha256
from types import ModuleType
from datetime import datetime
import time
def checked(path,pin):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()==pin
    return b
def module(name,path,pin):
    m=ModuleType(name)
    m.__file__=str(Path(path).resolve(strict=True))
    exec(compile(checked(path,pin),m.__file__,"exec"),m.__dict__)
    return m
F=module("ndframe","cl_mainline_coord_resume_20261226/takeover/records/nd_frame_30a.py","6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63")
B=F.B
meta=checked("cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/meta.json","be56e31ab72217de3f774bb56e64ce7416c9833fd8553da9540e1ed178f6134f")
out=checked("cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/stdout.txt","7be1fcc96666ae9bce58a4b9e54d1eb1951afff23111a887cfd2971b35143fbd")
err=checked("cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
scope="58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4"
checked("cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md",scope)
assert checked("cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5_r2.txt","1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd").splitlines()[-1]==b"RESULT: PASS"
end=int(datetime.fromisoformat("2026-12-30T16:30:00+08:00").timestamp())*10**9
frame,summary=F.receive(number=12873,stdout=out,stderr=err,meta_raw=meta,wrapper_rc=0,stdout_pin="7be1fcc96666ae9bce58a4b9e54d1eb1951afff23111a887cfd2971b35143fbd",meta_pin="be56e31ab72217de3f774bb56e64ce7416c9833fd8553da9540e1ed178f6134f",end=end,scope_evidence=scope,limits={k:(None,None) for k in B.finite.ROLES})

import json
Q=module('issue','cl_mainline_coord_resume_20261226/takeover/records/nd_issue_30a.py','4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7')
assert sha256(Path(B.__file__).read_bytes()).hexdigest()=='ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e'
evidence=sha256(checked('cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md','b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe')).hexdigest()
assert checked('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_SCOPE_29Q7.txt','8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6').splitlines()[-1]==b"RESULT: PASS"
assert sum(r[1]-r[2] for r in B._base)==12<<30 and sum(r[3] for r in B._base)==208<<20 and sum(r[4] for r in B._base)==704
admit=1798603935413724500
plan,quote=Q.open_plan(B,frame,attempt="P12_ND_29Q07",admitted_ns=admit,evidence=evidence,additional=())
assert quote==B.reservation(plan) and quote['cpu']==23 and quote['resources']['tasks']==8
import os
p=module('held_pack',"cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/pack07h.py","f0dfc0b6eac12da7b24c1780ef3435e27c438cf51f31532c5201599bfc0d1474")
j=p.bridge()
j.bind07(Path("cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q07_30H_register.json").resolve(strict=True),'3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344',12873)
registered=j.registered30()
j.desk30(F,Q,frame,existing=(plan,quote))
assert Q.same(registered,quote)
pins={"ol90":["cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/stdout.txt","9c868a1456f9e6792a11a00f1aa7d662579e3239fddf1339e848a6a5e9a59cc1"],"ml90":["cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/meta.json","29c5a13081a7f2dae2fc6a57103d03ffa369522f73227ef1e55932fd613c4a3d"],"zl90":["cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"rl90":["cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/request.txt","a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134"],"ol88":["cl131_post_seed2_tools/phase_b/ssh_log/12888_10.4.42.241/stdout.txt","f8a225971f4ae14f47aa70f85b9902eb5d39746ebf1ee1bd25a2b2473a3aa109"],"ol89":["cl131_post_seed2_tools/phase_b/ssh_log/12889_10.4.42.241/stdout.txt","d378469ec5d3460b1d41cbe94c989ffd350196b87244b92b140c93f3ad57d53f"],"ndco":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/HANDOFF_ND_COST_30C.md","d4703201043136feca6f7d0eb432f2f6c69b53b7d2220cad08ec430d90b14acd"],"ndcc":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/CLAIMS_HANDOFF_ND_COST_30C.txt","ec05012a797143c84278919be30d8b4556bcef225294969e4abfb8f8398c81af"],"k11hc":["cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/CLAIMS_REVIEW_C.txt","ba3f63c2a9aedeae773cb8cd0f570f96caa02975373b2c6b6825cb0505da2a30"],"ND_AUTHORITY_30H":["cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30H.md","9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce"],"cND_AUTHORITY_30H":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30H.txt","2a0c756dc45e1a51f8bc91f61abff90757f79d902a3cf5ae6dc57e9fd02cfcc3"],"ndregfile":["cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q07_30H_register.json","3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344"],"ndreg07t":["cl_mainline_coord_resume_20261226/takeover/records/nd_register_30h.txt","4cc338014419dc1db32c6c876925c62c365591f6f6b5f4c946f4a939a080725a"],"ndj7h":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/join07h.py","1d9235a25cd5eafbe03de8a7eb0509073981c3613321c4c13b481c7e500d8ed8"],"ng7h":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/foreground07h.py","84f25da3b74fc52e36b2ac6fbb085837d5b93c677deddebfb126a9b76e1165c1"],"nn7h":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/dispatch07h.ps1","c4d4659f2d5d6c4d6dac15f1c2b8b5e99171b424c4abf26035426b9f69b99b6e"],"np7h":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/pack07h.py","f0dfc0b6eac12da7b24c1780ef3435e27c438cf51f31532c5201599bfc0d1474"],"ncharge7":["cl_mainline_coord_resume_20261226/takeover/records/nd_30h_charge.json","d677ca6bb155e7711f6192f0e35e40b6f83a093cdce21f379a3bff6560751243"],"ndstatusG":["cl_mainline_coord_resume_20261226/takeover/records/NDP_CONTROL_30G.txt","8a0ee7c5a32d607603058596a2eaf432e021ee1c229b90bc2dd0821a737b021d"],"publich":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/public07h.txt","ce15e23765912fa77279f018b6828b4eedb49450c3d52afab5d009fcd54765d6"],"liveGt":["cl_mainline_coord_resume_20261226/takeover/records/live_30g.txt","94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce"],"ND06_ADMIN_30G":["cl_mainline_coord_resume_20261226/takeover/ND06_ADMIN_30G.md","776c428a3cfd699b4e827787f13162e9972705e3fcb2451ead8c6ed1ff22ac71"],"cND06_ADMIN_30G":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND06_ADMIN_30G.txt","309e1abe068976840540d5519c8431f540b613062583a3a784eb2ab58ccaa8b1"],"OBSERVE_P12_ND_30H_r2":["cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_30H_r2.md","7b193548bd70c6355d0e20dfb8b75db860530b9ca3b731fd662ce6855e60cb94"],"cOBSERVE_P12_ND_30H_r2":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_30H_r2.txt","c0b6cb09aed9f75ed26e5069c284645c27390e3f0d19a26c3b824b94ac704462"],"nhh":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/HANDOFF_ND_30H.md","7815c33feefc4be9f40157dffb90f6918154d278b6d1f6ca898e9e3f9ac97992"],"nch":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/CLAIMS_HANDOFF_ND_30H.txt","82a41fb0a6313b33f44510512fd60c01813bd34d032d59206ba1fba0b58547a4"],"dtpost":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_30a/HANDOFF_DENSE_30A1_r2.md","6b174d9a59e9e5dbf6bf3f01ce45bede36167955446d6c481a4493c1c7e33ed1"],"dtpostc":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_30a/CLAIMS_HANDOFF_DENSE_30A1_r2.txt","15680e04c11669233baf954c933c5a13a6c81378d97db897e0785847afba32ba"]}
raw={k:checked(f,pin) for k,(f,pin) in pins.items()}
for k in ('k11hc','ndcc','cND_AUTHORITY_30H'):
    assert raw[k].splitlines()[-1]==b'RESULT: PASS'
for k in ('ol88','ol89'):
    assert json.loads(raw[k])['state']=='RUNNING'
snapshot=json.loads(raw['ol90'])
m=json.loads(raw['ml90'])
assert m['rc']==0 and m['n']==12890 and m['host']=='10.4.42.241' and not raw['zl90']
assert m['stdout_sha256']==pins['ol90'][1] and m['request_sha256']==sha256(raw['rl90'].replace(b'\r\n',b'\n')).hexdigest()
u=snapshot['frame']
home=u['home']
assert 23 in u['affinity'] and u['sample']['pid_headroom']>=8 and u['sample']['quota_microcores']>=1000000
assert home['device']==json.loads(out)['frame']['home']['device'] and home['inode']==json.loads(out)['frame']['home']['inode']
# This is a second scheduling estimate, not a change to the original nomination.
additional_growth_gib={'AB29K01':2,'WF29K01':2,'DT30A01':10}
free=u['sample']['usable_bytes']
tail=free-((32+8+sum(additional_growth_gib.values()))<<30)
floorbytes=(400+64)<<20
floornodes=1088+128
assert min(tail,home['free_bytes']-floorbytes,home['free_inodes']-floornodes)>=0
rows={k:tuple(v) for k,v in json.loads(raw['ncharge7'])['record'].items()}
assert rows=={'other_control':(9969664,135168,135,11),'other_private':(65536,0,5,0)}
assert rows['other_control'][0]-rows['other_control'][1]==9834496 and rows['other_control'][2]-rows['other_control'][3]==124
decision=Q.choose(B,plan,quote,rows=rows,directory_and_metadata_bytes=1<<20,max_decimal_digits=4300,owner_costs_checked=True,deployment_bound=True,observer_bound=True)
root=Path(__file__).resolve().parent
rec=root/'P12_ND_29Q07_30H_debit.json'
termsout=root/'P12_ND_29Q07_30H_terms.json'
def save(path,obj):
    data=json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    with path.open('xb') as h:
        assert h.write(data)==len(data)
        h.flush()
        os.fsync(h.fileno())
    assert path.read_bytes()==data
    print(path.name,len(data),sha256(data).hexdigest(),flush=True)
assert not rec.exists() and not termsout.exists()
current=time.time_ns()
assert quote['admitted_ns']<=current<end and 0<=current-u['sample']['end_ns']<3600*10**9
save(rec,dict(attempt=plan.attempt,valid_from_ns=current,valid_until_ns=end,registration=j.box(registered),once=1,confirmed_charge=rows,secondary_available=free,extra_growth_estimate_gib=additional_growth_gib,secondary_remainder=tail,system_gib=8,external_quota='unknown',pins={k:v[1] for k,v in pins.items()}))
echo=j.decode(json.loads(rec.read_bytes())['registration'])
terms,budget=j.debit_echo(F,Q,plan,decision,echo,registered)
Q.check_terms(quote,terms)
doc=dict(terms=terms,quote=registered,valid_from_ns=current,valid_until_ns=end,floor_bytes=floorbytes,floor_nodes=floornodes)
assert set(doc)|{'grant_bytes','observer','paths'}==p.SECTIONS['desk']
assert Q.same(j.decode(j.box(doc)),doc)
save(termsout,j.box(doc))
print('Single desk debit. No remote execution. Current schedule',free,tail,'CPU',quote['cpu'],'end',end)
