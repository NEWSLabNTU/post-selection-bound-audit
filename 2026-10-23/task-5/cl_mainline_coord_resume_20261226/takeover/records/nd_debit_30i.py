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
Q=module('issue','cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/nd_issue_30i.py','223f2123a5596ace830610ccf940777128703b76dbff296252603d7a86e1582e')
assert sha256(Path(B.__file__).read_bytes()).hexdigest()=='ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e'
evidence=sha256(checked('cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md','b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe')).hexdigest()
assert checked('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_SCOPE_29Q7.txt','8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6').splitlines()[-1]==b"RESULT: PASS"
assert sum(r[1]-r[2] for r in B._base)==12<<30 and sum(r[3] for r in B._base)==208<<20 and sum(r[4] for r in B._base)==704
admit=1798605573803999200
plan,quote=Q.open_plan(B,frame,attempt="P12_ND_29Q08",admitted_ns=admit,evidence=evidence,additional=())
assert quote==B.reservation(plan) and quote['cpu']==23 and quote['resources']['tasks']==8
import os
p=module('held_pack','cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/pack08i.py','0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295')
j=p.bridge()
j.bind08(Path('cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q08_30I_register.json').resolve(strict=True),'eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7',12873)
registered=j.registered30()
j.desk30(F,Q,frame,existing=(plan,quote))
assert Q.same(registered,quote)
pins={"ol90":["cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/stdout.txt","9c868a1456f9e6792a11a00f1aa7d662579e3239fddf1339e848a6a5e9a59cc1"],"ml90":["cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/meta.json","29c5a13081a7f2dae2fc6a57103d03ffa369522f73227ef1e55932fd613c4a3d"],"zl90":["cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"rl90":["cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/request.txt","a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134"],"ol91":["cl131_post_seed2_tools/phase_b/ssh_log/12891_10.4.42.241/stdout.txt","134b124cf2e1a3073a98be56233cd3c392fa58f75b35a4a88db603f9d21a9838"],"ol92":["cl131_post_seed2_tools/phase_b/ssh_log/12892_10.4.42.241/stdout.txt","b7956efb9b976e8dfd5d71e836fe1ab9d09f7a35aa714114387c6b7c196dd40f"],"ndco":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/HANDOFF_ND_COST_30C.md","d4703201043136feca6f7d0eb432f2f6c69b53b7d2220cad08ec430d90b14acd"],"ndcc":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/CLAIMS_HANDOFF_ND_COST_30C.txt","ec05012a797143c84278919be30d8b4556bcef225294969e4abfb8f8398c81af"],"k11hc":["cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/CLAIMS_REVIEW_C.txt","ba3f63c2a9aedeae773cb8cd0f570f96caa02975373b2c6b6825cb0505da2a30"],"ND_AUTHORITY_30I":["cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30I.md","447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf"],"cND_AUTHORITY_30I":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30I.txt","3d2265c2149c08dd3f86b9cc654bb67de869b6a33d451941921986b8f804513e"],"nr8file":["cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q08_30I_register.json","eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7"],"ndreg08t":["cl_mainline_coord_resume_20261226/takeover/records/nd_register_30i.txt","622c3385269ae536c0e0911f3dde1e7f1ce5866906e06c6b31e6da4c8a0f94da"],"nj8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/join08i.py","14fce1e8ce55bbf9e51a1e8b168b498b69822987b9ac26b1894d3501a9cfddc1"],"ng8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/foreground08i.py","aad8cd5ecced526d6f610e38f28064673427a5c258afb6bd64384d956e5da932"],"nn8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/dispatch08i.ps1","79460a3e7b69f47234ea3aa1777517ce7142bceffa35eb1d17c8816459e722b1"],"np8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/pack08i.py","0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295"],"ni8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/image08i.json","79e58379c97428b028609c24c1b28b3b351dfd8e03f9f941ccec99be3b3bd171"],"is8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/records/hold08i.txt","2cf36f669a991bfd54f96b3d91afe431bb88636c1a2a8ed3656a07374bd8cc3a"],"pu8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/public08i.txt","c0cb5cba39fc1cb5cfd0f07c8d91a445674f8ef397e0cff7fd238468435d0a30"],"liveIt":["cl_mainline_coord_resume_20261226/takeover/records/live_30i.txt","556f1b707a67382d32251eb4eac48c0f3b6f7f939c97e6a0810db942d9aa1a5f"],"ndret7":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/HANDOFF_ND_RETURN07.md","296fbdc7d0832cd783b7680637720d96a17dede82ba211913ac208561bc1a083"],"ndret7c":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/CLAIMS_HANDOFF_ND_RETURN07.txt","637d53edcf82a90d171e3c90356855b6580d9d15ba90c915f9c3e8f9c83332e6"],"OBSERVE_P12_ND_30H_r2":["cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_30H_r2.md","7b193548bd70c6355d0e20dfb8b75db860530b9ca3b731fd662ce6855e60cb94"],"cOBSERVE_P12_ND_30H_r2":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_30H_r2.txt","c0b6cb09aed9f75ed26e5069c284645c27390e3f0d19a26c3b824b94ac704462"],"c8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/custody08i.py","9cdeb29d8fce9d37e4e163dfb35c1021a9090f056f62f89c58d3a8f335511acc"],"ev8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/records/verify08i.txt","c942edb95809a34efb0ef4fd25d0244595a2be187ea812af449bd38d5280b7cd"],"nloc8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/local08.json","a0d587f374af60a803c8d53ba547737ee771fb49722849a3232e6963e436cfb2"],"nord8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/fixed/ordinary08.json","eff2ff48593d45b0747c320c633d2a05a4a613a60c795328600d1b372cda42ec"],"rv8":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/records/release08i.txt","bd6f889dff93c4888b7bb22d13ad6feffd6dc93ae58ba4bc43e813a38673ce9b"],"dtpost":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_30a/HANDOFF_DENSE_30A1_r2.md","6b174d9a59e9e5dbf6bf3f01ce45bede36167955446d6c481a4493c1c7e33ed1"],"dtpostc":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_30a/CLAIMS_HANDOFF_DENSE_30A1_r2.txt","15680e04c11669233baf954c933c5a13a6c81378d97db897e0785847afba32ba"]}
raw={k:checked(f,pin) for k,(f,pin) in pins.items()}
for k in ('k11hc','ndcc','cND_AUTHORITY_30I'):
    assert raw[k].splitlines()[-1]==b'RESULT: PASS'
for k in ('ol91','ol92'):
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
rows={}
assert raw['is8'].splitlines()[-1]==b'RESULT: PASS'
for ln in raw['is8'].decode().splitlines():
    z=ln.split()
    if z and z[0] in ('other_control','other_private'):
        assert z[0] not in rows and z[1:9:2]==['gross_bytes','reflected_bytes','gross_nodes','reflected_nodes']
        rows[z[0]]=tuple(map(int,z[2:9:2]))
assert rows=={'other_control':(10063872,0,139,0),'other_private':(65536,0,5,0)}
assert sum(x[0]-x[1] for x in rows.values())==10129408 and sum(x[2]-x[3] for x in rows.values())==144
decision=Q.choose(B,plan,quote,rows=rows,directory_and_metadata_bytes=1<<20,max_decimal_digits=4300,owner_costs_checked=True,deployment_bound=True,observer_bound=True)
root=Path(__file__).resolve().parent
rec=root/'P12_ND_29Q08_30I_debit.json'
termsout=root/'P12_ND_29Q08_30I_terms.json'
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
