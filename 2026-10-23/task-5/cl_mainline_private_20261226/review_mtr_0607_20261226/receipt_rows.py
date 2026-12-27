from pathlib import Path
from hashlib import sha256
import re
PINS={"A13":["cl131_post_seed2_tools/phase_b/ssh_log/6368_10.4.42.241/stdout.txt","7189bf6f46009b919e87ec1d9ddd8b725771510e5aa4bddfff06f12bd3ff4bec"],"A27":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"A41":["cl131_post_seed2_tools/phase_b/ssh_log/6419_10.4.42.241/stdout.txt","4ac0627401ec11e18f475ba10cdc36850fac8c0b415d24bd8a643c4463ea29a9"],"B31":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/records/prepare01.txt","d7b0f481bda2627c04a87b45922b665a33955fab0dee0d66da4e0900a89690b3"],"B32":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/records/synthetic01.txt","69bf6efa8836268b4da1c9e92a113af5089be76f48f6cf9656954568d36e7d30"],"B29":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/PACK.sha256","f80b622ab370cdd77d05e7a06dac8767324d86f925b50b9ee7408c208ed13793"],"B13":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py","e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"],"B14":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s07/candidate_01/mtr_binding.py","b247c9cab43f82cf9f32fa46cac8cec6c65f0a25280011fd16cb203fb20719dd"],"A34":["cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"]}
def check(k,a,e):
    print(k,'observed',a,'expected',e)
    if a!=e:raise ValueError(k)
txt={}
for k,(path,h) in PINS.items():
    b=Path(path).read_bytes()
    check(k,sha256(b).hexdigest(),h)
    txt[k]=b.decode('utf-8-sig').splitlines()
for k,expected in [('B31',116),('B32',188)]:
    seen=[]
    for i,z in enumerate(txt[k],1):
        if ' observed ' not in z or ' expected ' not in z:continue
        key,r=z.split(' observed ',1)
        a,e=r.split(' expected ',1)
        check(f'{k}#{i} '+key,a,e)
        seen.append(key)
    check(k+' comparison count',len(seen),expected)
check('index',txt['B31'][-1],'index '+PINS['B29'][1])
check('only PC',txt['B32'][-1],'PASS PC ONLY')
file_id=txt['A13'][7].split()
check('two historical metadata points identical',file_id==txt['A41'][7].split(),True)
check('literal path same',file_id[1] in txt['A27'][20],True)
check('historic size and mtime only',file_id[-2:],['50936357525','1795341705'])
for k in ['B13','B14']:
    check(k+' candidate pin',txt[k][6].split("'")[1],PINS['A34'][1])
print('PASS. No program entry. No real station check.')