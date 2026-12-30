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
admit=int(datetime.fromisoformat("2026-12-30T10:39:30+08:00").timestamp())*10**9
plan,quote=Q.open_plan(B,frame,attempt="P12_ND_29Q06",admitted_ns=admit,evidence=evidence,additional=())
assert quote==B.reservation(plan) and quote['cpu']==23 and quote['resources']['tasks']==8
import os
p=module('held_pack',"cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/pack_live.py","32710db2035612145ca5d454de78d5db93ea9e6de729521ac778833cf3d7f9f8")
j=p.bridge()
registered=j.registered30()
j.desk30(F,Q,frame,existing=(plan,quote))
assert Q.same(registered,quote)
pins={"ol82":["cl131_post_seed2_tools/phase_b/ssh_log/12882_10.4.42.241/stdout.txt","fc4e89316fc97c384f41c2a9268c977b38a9f8dccb454984c570fdc714d25735"],"ml82":["cl131_post_seed2_tools/phase_b/ssh_log/12882_10.4.42.241/meta.json","cb7caf0d6bdd1be09a3d60668517e63d2aaca89c4664b36b25df483a83fb430e"],"rl82":["cl131_post_seed2_tools/phase_b/ssh_log/12882_10.4.42.241/request.txt","a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134"],"zl82":["cl131_post_seed2_tools/phase_b/ssh_log/12882_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"ol83":["cl131_post_seed2_tools/phase_b/ssh_log/12883_10.4.42.241/stdout.txt","90e592b8d18797108bbba4078042a635d52c892d479a5fe40521ca173114fa1c"],"ol84":["cl131_post_seed2_tools/phase_b/ssh_log/12884_10.4.42.241/stdout.txt","e318679b5b2e1737d4af253263425a49ada55da9576107c2bc64ff43889ad205"],"ndco":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/HANDOFF_ND_COST_30C.md","d4703201043136feca6f7d0eb432f2f6c69b53b7d2220cad08ec430d90b14acd"],"ndcc":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/CLAIMS_HANDOFF_ND_COST_30C.txt","ec05012a797143c84278919be30d8b4556bcef225294969e4abfb8f8398c81af"],"k11hd":["cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/REVIEW_C.md","54d1700ee07a5f0edbd2704fc9e354f0056fd2b614a0895ab1bda006e09fe666"],"k11hc":["cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/CLAIMS_REVIEW_C.txt","ba3f63c2a9aedeae773cb8cd0f570f96caa02975373b2c6b6825cb0505da2a30"],"ncostraw":["cl_mainline_coord_resume_20261226/takeover/records/nd_30e_charge.json","d4b80c8ada9cd1ac2ef4d74c316c6d93add21c8a3e9aab066e55b359e1cac118"],"nps":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/dispatch_live.ps1","3ed76479768457a047efe04f386ee0d2edd9fb08b4c30b2b70901f4a858bf533"],"nmap":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/ordinary30a.json","33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672"],"njoin":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/join_live.py","0d7983f5d63eef6ce9d90f4fd172fbe48f593d9ae239ea60bdcff66213ec8b6c"],"nfg":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/foreground6_r3.py","bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e"],"nlink":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/records/link.txt","e11b30dd9bbf2bc264471e5e4959c72a0963039fd2d05d965c57f9adb1cc6440"],"ND_AUTHORITY_30C":["cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30C.md","380caf1345ecd04c93001aaacb7e079170003037f8ad429cb2a0bbf44f8f1a8d"],"cND_AUTHORITY_30C":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30C.txt","6f5ee70c13fc098841a3a96853b7975e86b82d2cc008f6f0a7e7cbab6d114dfa"]}
raw={k:checked(f,pin) for k,(f,pin) in pins.items()}
for k in ('k11hc','ndcc','cND_AUTHORITY_30C'):
    assert raw[k].splitlines()[-1]==b'RESULT: PASS'
for k in ('ol83','ol84'):
    assert json.loads(raw[k])['state']=='RUNNING'
snapshot=json.loads(raw['ol82'])
m=json.loads(raw['ml82'])
assert m['rc']==0 and m['n']==12882 and m['host']=='10.4.42.241' and not raw['zl82']
assert m['stdout_sha256']==pins['ol82'][1] and m['request_sha256']==sha256(raw['rl82'].replace(b'\r\n',b'\n')).hexdigest()
u=snapshot['frame']
home=u['home']
assert 23 in u['affinity'] and u['sample']['pid_headroom']>=8 and u['sample']['quota_microcores']>=1000000
assert home['device']==json.loads(out)['frame']['home']['device'] and home['inode']==json.loads(out)['frame']['home']['inode']
# This is a second scheduling estimate, not a change to the original nomination.
additional_growth_gib={'AB29K01':6,'WF29K01':6,'DT30A01':20}
free=u['sample']['usable_bytes']
tail=free-((32+8+sum(additional_growth_gib.values()))<<30)
floorbytes=(400+64)<<20
floornodes=1088+128
assert min(tail,home['free_bytes']-floorbytes,home['free_inodes']-floornodes)>=0
rows={k:tuple(v) for k,v in json.loads(raw['ncostraw'])['record'].items()}
assert rows=={'other_control':(8802304,135168,23,11),'other_private':(65536,0,5,0)}
decision=Q.choose(B,plan,quote,rows=rows,directory_and_metadata_bytes=1<<20,max_decimal_digits=4300,owner_costs_checked=True,deployment_bound=True,observer_bound=True)
root=Path(__file__).resolve().parent
rec=root/'P12_ND_29Q06_30E_debit.json'
termsout=root/'P12_ND_29Q06_30E_terms.json'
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
