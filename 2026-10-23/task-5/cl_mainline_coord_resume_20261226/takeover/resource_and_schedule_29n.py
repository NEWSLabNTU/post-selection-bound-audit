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
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "5937": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/SOFTWARE56.json",
  "c66878293d1ef7678c6c39214decedcd4d8e33311f48401cab492d22113102c2"
 ],
 "6137": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/HANDOFF_RUNTIME.md",
  "783912e2d5ac3926ae669cbcd544d015a16981f6af331976b061c116280513d9"
 ],
 "6138": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/CLAIMS_HANDOFF_RUNTIME.txt",
  "e662fb0130adfec5c2f4cabf70797c0c17b96bd88db8fb1c8abb5963806ca3d6"
 ],
 "6139": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/capacity_29n.sh",
  "1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad"
 ],
 "6148": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "6149": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "6160": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12833_10.4.42.241/meta.json",
  "c7f131370c02288856533398e4048c25e3ef59b1e8b193c3fb0305135e57dcec"
 ],
 "6161": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12833_10.4.42.241/stdout.txt",
  "d26719c9bed44e5eff341ea0840150ebd761d44ebe9290351906813cdf505095"
 ],
 "6164": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12834_10.4.42.241/meta.json",
  "2630bb20c677fbe45ce0a707d8fa9de71d133e4769b663ed5dc8fc825af8c463"
 ],
 "6165": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12834_10.4.42.241/stdout.txt",
  "173437f995a209fd21eb6e4ebcdf697488ac6728e0eb30d5b73f437b00082f70"
 ],
 "6169": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/P12_scope_29K_15.txt",
  "d03313046d555d3742598ef10fdb88548e4b56d417a4c70f3676fb1b3d278f3d"
 ],
 "6170": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_RESOURCE_ONLY_29N.md",
  "2071d874f195c060079bcf968af81732d5cd87908cab5a02e0c1c2bd2add8541"
 ],
 "6171": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_RESOURCE_ONLY_29N.txt",
  "7e111644a0678de72d7c3d600188cda91e2c812fc4c590d84f6c9f4d64ca4aad"
 ],
 "6172": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
  "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
 ],
 "6173": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/records/source.post",
  "185b2606d8b8a170a5731f3463d69a58c84a0700e3a94e263124ad4dc61026c4"
 ],
 "6174": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/REQUEST_DENSE_BATCH_29N.json",
  "3a54cabb2e8a8c0616353948cffd577854caede98294778f03fbe5039b871d4d"
 ],
 "6175": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/placement_n/PLACEMENT_ORDER_UPDATE.md",
  "8811b42d2cb88de9f22ed3a3ffac676f6ed97f7aa04d66f20ff0b50eab163a7c"
 ],
 "6176": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/placement_n/CLAIMS_PLACEMENT_ORDER_UPDATE.txt",
  "14af7a3bba552a13ce20d9a773d71781ca786c49639840a10376a9f8d6a9742e"
 ],
 "6177": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/placement_n/records/condition01.txt",
  "f8575175673e1fdde33f98a0240a387d7230aa2fad84ef58a8b99b0b05384da7"
 ],
 "6178": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/next_n/PLAN_N.md",
  "4bd5ad938714321462109496617dacf3fa3fc84e7696d56fcd5907b1d32bc63b"
 ],
 "6179": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/primary_sign_continued_29n.json",
  "1da0f9b200cf0146a85477cb2a25a690e6331a3b258b82d7487b845983086113"
 ],
 "6180": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/fitcore.py",
  "90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5"
 ],
 "6181": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/worker.py",
  "15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30"
 ],
 "6182": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/inputs.py",
  "9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9"
 ],
 "6183": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/launch241.py",
  "4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7"
 ],
 "6184": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/plan.md",
  "405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"
 ],
 "6185": [
  "cl1330_keyan10/wf/WF241_RECEIPT_r2.md",
  "612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce"
 ],
 "6190": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12835_10.4.42.241/meta.json",
  "7c9de6154287492bededef21484d84a7a2dd42c5968c250dcba6a174a97e2fd0"
 ],
 "6191": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12835_10.4.42.241/stdout.txt",
  "d4832d31a484d80a480f61d3b6fe9831a39e1dae7fb6490dc7f4aa76be41a9d7"
 ],
 "6192": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12835_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6193": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12835_10.4.42.241/request.txt",
  "0da09e7cf90f33e42d1d0f7d2861d9df56c3cc741da41bab5e1d57849c0d9a45"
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

for j in [6137,6148,6170,6175]:pair(j)
def receipt(base,n,src):
    m=json.loads(v[base])
    for key,exp in [('n',n),('host','10.4.42.241'),('rc',0),('request_sha256',pins[str(src)][1]),('stdout_sha256',pins[str(base+1)][1]),('stderr_sha256',sha(b''))]:
        check(key,m[key],exp)
    check('recorded script',v[base+3]==v[src],True)
    check('empty',v[base+2],'')
    print('TIMES',m['start'],m['end'])
    return v[base+1].strip()
a=json.loads(receipt(6190,12835,6139))
check("aggregate",a["state"],"sample_only")
check("time",a["start_ns"]<=a["end_ns"],True)
check("size",[a["usable_bytes"],a["host_bytes"],a["hard_headroom_bytes"],a["quota_microcores"],a["pid_headroom"]],[98547527680]*3+[24000000,337767])
G=2**30
check("spare before growth",a["usable_bytes"]-(32*2+8)*G,21238116352)
print("one two GiB after growth=0 before and after reserve",a["usable_bytes"]/G, a["usable_bytes"]/G-40,a["usable_bytes"]/G-72)
check("pre-filter", "before final truth filtering" in v[6172].splitlines()[24], True)
d=json.loads(v[6174])
check("increment",d['origin_proof']['receipt'],pins['6173'][1])
check("unissued",d['issued'],False)
check("old slot wall",[line.split('|')[4].strip() for line in v[6185].splitlines()[12:15]],['901 秒']*3)
check("old candidate axis", [len(ast.literal_eval(t.value)) if t.targets[0].id!='N_GRID' else ast.literal_eval(t.value) for t in ast.parse(v[6180]).body if isinstance(t,ast.Assign) and isinstance(t.targets[0],ast.Name) and t.targets[0].id in ('N_GRID','LAM8','ALPHAS')], [12,5,8])
print('transfer shortfall',466392012930-194048991232-166958366720)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
