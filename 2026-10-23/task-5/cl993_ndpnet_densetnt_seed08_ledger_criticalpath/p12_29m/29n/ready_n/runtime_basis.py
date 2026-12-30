"""29N Dense. Ordinary software and control records only."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
T=D.parents[3]
pins={"C27":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C1800":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C4038":["cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],"C5806":["cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md","c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"],"C5927":["cl_mainline_coord_resume_20261226/takeover/P12_AND_DEV08_EXECUTORS_29N.md","37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"],"C5978":["cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md","2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"],"C6017":["cl_mainline_coord_resume_20261226/takeover/shared_nd_dt_29n/HANDOFF_SHARED_ND_DT_29N.md","e6561b3246eb176fdf1f75152a9818a7a4e41aee3dda3c705c54158694cba7a5"],"C6041":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/records/accept.post","89d898118482b99b139cc71584e3c045ad3f0db0416263fa65db7526d7dc5843"],"C6042":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/records/environment_once.post","677b3cd31806cdb607607d24ebf1325783d7e842e9639fdc608b6e2fb6d24669"],"C6043":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/accept.plan","00acb53c8ed0451a142d67feadd62793c8b53f2a7d56d6d7528865bafcfeb66b"],"C6044":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/REQUEST_P12_DENSE_29N_R3.json","d522a3933d77409869edd3532dff279e826abf901c5b14f224d5c2dbdf7f231c"],"C6045":["cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/HANDOFF_FIT.md","d691f179286ea36126153b45deb2762e5e49140736ea48f28345b57035595696"],"C6046":["cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/CLAIMS_HANDOFF_FIT.txt","d66b9073b191d7418172456db7f06fc89a9493efffc0008183659906e1437086"],"C6052":["cl_mainline_coord_resume_20261226/takeover/p12_dt_runtime_29m/stage.py","c9861edf1dd978c53562f1da85f325b58347a13a0742c7d5bad5fdfb5e1de0f8"],"C6053":["cl_mainline_coord_resume_20261226/takeover/p12_dt_runtime_29n/stage.py","c9861edf1dd978c53562f1da85f325b58347a13a0742c7d5bad5fdfb5e1de0f8"],"C6057":["cl_mainline_coord_resume_20261226/takeover/p12_dt_runtime_29n/verify.py","ac7d8e1b7142864707809919edc6228b61686a2af440b743d23bc3c13e1163d6"],"C6062":["cl_mainline_coord_resume_20261226/takeover/records/env_verified_29n.txt","5b92bee3f38f78fead1d491ade7f13e3ffdf135ae7c497d96c8313169c795bf3"],"C6067":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/ready_n/PLAN.md","a44a8f8ca8f2240f4cd6422d3ef6393551f4b486d5d25febf8d96aaa5154e15a"],"C6068":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/ready_n/records/first.txt","4fe2e08583a37ab0cfd5f39bd03ac1e0793ab36c2a958555595903c3df07651d"],"C6070":["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/ready_n/origin_local.py","2a23adad5b898346babe5303dde4e4f423ad6a5e4b50529ca92be970b5241387"]}
def compare(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise ValueError(name)
def content(k):
    return (T/pins[k][0]).read_bytes()
def lines(k):
    return content(k).decode('utf-8-sig').splitlines()
for k,(file,h) in pins.items():
    compare(k,sha256(content(k)).hexdigest(),h)
compare('common fit',lines('C6046')[-1],'RESULT: PASS')
compare('common declared',lines('C6046')[1],'draft sha256 after fill: '+pins['C6045'][1])
compare('installation ready',lines('C6062')[-1],'PC ONLY READY')
compare('absence in old run',any("No module named 'scipy'" in x for x in lines('C6041')),True)
compare('first failure',any("exit observed=1 expected=0"==x for x in lines('C6041')),True)
compare('absence in old diagnostic','scipy None' in lines('C6042'),True)
compare('runtime in place',(T/'cl_mainline_coord_resume_20261226/takeover/p12_dt_runtime_29n/py312/Scripts/python.exe').is_file(),True)
compare('new work unused',(D.parent/'joint_n/fit_r3/env02').exists(),False)
print('RUNTIME PRECHECK PASS')