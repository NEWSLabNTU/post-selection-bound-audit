# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2042":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py","93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6"],"2400":["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md","329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595"],"2401":["cl_mainline_second_use_20261226\\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt","89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96"],"2402":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_two118_27.json","eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1"],"2420":["cl_mainline_coord_resume_20261226\\takeover\\PREP_NUPLAN_118_K407_CHECK08_20261227.md","de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900"],"2421":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt","b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446"],"2424":["cl829_mtr_formal_training_entry\\exec\\cl1330_nuplan_pc_20261222\\s07\\prod_r1\\jobs\\checks_gpu1_s07\\gpu1_cert_off_s07.json","25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276"],"2426":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\tools\\judge_k4.py","87bacccb81a75feab38d727ad2a9dc3960564b38c62d6b086296f3d9c30ba7d0"],"2434":["cl829_mtr_formal_training_entry\\exec\\eval_4090_production_20261212\\tools\\compare_ledgers.py","8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d"],"2453":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_NUPLAN_118_PC_PATH_20261227.md","5861250ef4ffcbd2e2adfbb701f207df840608c7ca1e820f05d16290cf71d263"],"2454":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_NUPLAN_118_PC_PATH_20261227.txt","cfff7be40ced72c933a02464cf10dc78ff0a195e69b610c4747bd8eddb9b70e0"],"2471":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\pack07.py","edd77396e767c5cc4f189daaf5fd28a81d2cb9bd8e0a98a1cb3b20452dbb9387"],"2472":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\records\\pack07.txt","f9238dfbe0c82e8ba6bb18bc486de9f8dd06e406ed4e05b224ee084fe99cf269"],"2473":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\diagnose07.py","70b399ea218f3b2351c6d28a96ffdcbde9a46c36795c51a897cb4a1392252da0"],"2474":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\records\\diagnose07.txt","0daeae605286e46777d0a56af14df562939ee19bdb7f49e54ebbef2480e9e958"],"2475":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\k407.py","b8debaceb2da0fd99a2600a4b1dc3ef531e3531a29817cf80de361b742b736ab"],"2476":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_C01.pins.json","30cf8b02fef902bef2d740872b78cce822565cd2ac7a55d70c7388070067824d"],"2477":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_C01.json","703ae5cce2da426cf8c9c383ddbe541c4baf6c4a2673647e81e340742c2f6aae"],"2478":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\ledger_4090_s07_g0.py","3e3bd0f782fd14b8d1d900d4a269d001fd48cc7fcb0bbbd7df892c0d9f94503a"],"2479":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\EVAL_07_118_GPU0.json","7a4d21b67dc07c44c8986a7dab251df167185327932cd348c73c97020cc01315"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)

import base64,zlib,re
for i in [2400,2420,2453]:rc(i)
p=json.loads(buf[2476])
data={'base.json':buf[2424],'target.json':buf[2477],'ledger_4090_s07_g0.py':buf[2478],'EVAL_07_118_GPU0.json':buf[2479],'judge_k4.py':buf[2426],'compare_ledgers.py':buf[2434],'k407.py':buf[2475]}
check('seven', {k:sha(v) for k,v in data.items()},p['files'])
denied=re.compile(lines(2042)[19].split('r"',1)[1].rsplit('"',1)[0])
for k,v in data.items():check(k,denied.findall(v.decode()),[])
a=json.dumps([p,{k:base64.b64encode(v).decode() for k,v in data.items()}],sort_keys=True).encode()
b=base64.b64encode(zlib.compress(a,9))
check('json',sha(a),'1e790919a70ab4bb2c2fd54173828890637a6ad6fbcf6935926bd6e7198cbea3')
check('pack',sha(b),'6efd2208eb630e3b9de6dc184cfd339a0a6cbdaca5914664d2e443f32ffb6dae')
check('failure',[(m.start(),m.group()) for m in denied.finditer(b.decode())],[(30409,'su')])
check('last',lines(2472)[-1],'ValueError: C denied words')
check('roundtrip',sha(zlib.decompress(base64.b64decode(b))),sha(a))
check('after',own(),sys.argv[1])
print('RESULT: PASS')
