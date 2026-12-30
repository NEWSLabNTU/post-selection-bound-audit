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
 "5578": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_cache_29m/REPORT_CACHE_29M.md",
  "dcb0e2fa27ddc5f792d5cccb539bdf0d4f5476b8ee1891c1f5776827be47a0b7"
 ],
 "5937": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/SOFTWARE56.json",
  "c66878293d1ef7678c6c39214decedcd4d8e33311f48401cab492d22113102c2"
 ],
 "5941": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/stdout.txt",
  "9fc306f978b9e74a133fce54a2fb3c3d75512c8304f1d550a94a0ff947256c9e"
 ],
 "5962": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/WORKSPACE_29N.md",
  "ba581b92880a4e7f096b65eeff67ee8f6da7256dafea603edf41dae2df8a1e3e"
 ],
 "5963": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/CLAIMS_WORKSPACE_29N.txt",
  "a894ddc851baa9d421217c9628de3e186a02a3f5d21a31daf1ec27db10fdacc6"
 ],
 "5971": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/P06_EXTRA_REASON_29N.sh",
  "60081f7edc50259d5e3d17bc9529cf7fe0b91102771a1d68496ae07912ac22db"
 ],
 "6017": [
  "cl_mainline_coord_resume_20261226\\takeover\\shared_nd_dt_29n/HANDOFF_SHARED_ND_DT_29N.md",
  "e6561b3246eb176fdf1f75152a9818a7a4e41aee3dda3c705c54158694cba7a5"
 ],
 "6018": [
  "cl_mainline_coord_resume_20261226\\takeover\\shared_nd_dt_29n/CLAIMS_HANDOFF_SHARED_ND_DT_29N.txt",
  "dabef7e5787b0718200177389719ff1b7b7b3fa85392423197c971094d3c2d69"
 ],
 "6019": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_ORIGIN_AND_SETUP_29N.md",
  "30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be"
 ],
 "6020": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt",
  "f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df"
 ],
 "6026": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/PLAN_SOFTWARE_29N.md",
  "ecd4708c8f21624f30028a49b5130d18e51b9d2dea8481acc2ea9d251c2b21da"
 ],
 "6027": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_PLAN_SOFTWARE_29N.txt",
  "823b4abf0d1662a60aca1eb6e6e07f887763e2b51dac7534c7d375fc30cbc0d5"
 ],
 "6028": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/origins_n.txt",
  "8bcb45dca852f4cc8b694b386caddbc88b16280d1cf06dcd691dbfe5c55c8f19"
 ],
 "6029": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/joint_n/HANDOFF_C125.md",
  "4d3729d388004e40eebc3ec430c082c57fb1dda9eacb87c8e85380988b5ec02d"
 ],
 "6030": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/joint_n/CLAIMS_HANDOFF_C125.txt",
  "d64736c91a6116cc329f505d140b24b436ccc41bfe14680003c638bd57ec133c"
 ],
 "6038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/P07_VERSION_29N_r2.sh",
  "ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5"
 ],
 "6039": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_DELTA_ACTIONS_29N_r3.md",
  "5cc339bff63849380bac0f21a34e133dadb02115fb4f61933949ad4c2e0ae661"
 ],
 "6040": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_DELTA_ACTIONS_29N_r3.txt",
  "f9d8a393b8e22961eedc188de99f5e68f794cbd6bf6d725fa0deb9bd38101d8f"
 ],
 "6041": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/records/accept.post",
  "89d898118482b99b139cc71584e3c045ad3f0db0416263fa65db7526d7dc5843"
 ],
 "6042": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/records/environment_once.post",
  "677b3cd31806cdb607607d24ebf1325783d7e842e9639fdc608b6e2fb6d24669"
 ],
 "6044": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/REQUEST_P12_DENSE_29N_R3.json",
  "d522a3933d77409869edd3532dff279e826abf901c5b14f224d5c2dbdf7f231c"
 ],
 "6045": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/HANDOFF_FIT.md",
  "d691f179286ea36126153b45deb2762e5e49140736ea48f28345b57035595696"
 ],
 "6046": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/CLAIMS_HANDOFF_FIT.txt",
  "d66b9073b191d7418172456db7f06fc89a9493efffc0008183659906e1437086"
 ],
 "6047": [
  "cl1329_keyan11/aux_29m_a24/HANDOFF_A24_M.md",
  "e9ed5cfb75d9502a4740c933949877f8c113f281cf3df546bf6155b579ff5cf3"
 ],
 "6048": [
  "cl1329_keyan11/aux_29m_a24/CLAIMS_HANDOFF_A24_M.txt",
  "01463685cfd687df74d4c5eba85b52d5ce6a5b1c6fa75e6a3b3c279ca4aa6a77"
 ],
 "6049": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/HANDOFF_P09_WRITER_HOST_29N2.md",
  "a94981628f0e3afe5c4e70ac0234fb50ea5ef0cc9b7bbea2a5c600237973005e"
 ],
 "6050": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/CLAIMS_HANDOFF_P09_WRITER_HOST_29N2.txt",
  "b701a8218a00714276e872387701bab6d67f5226effa10c576688b49bd9726fb"
 ],
 "6051": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/ready_n/records/index_c125_n.txt",
  "b0fda77d0581719d5c7a11b8d0c598631e38d7ff2f2d79d90e59ca4083ad4ccd"
 ],
 "6055": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/records/first.txt",
  "8fcdc42a9e18d0761775c32e08952165fdf3810d0d7c51d67284e482ff1b2463"
 ],
 "6062": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/env_verified_29n.txt",
  "5b92bee3f38f78fead1d491ade7f13e3ffdf135ae7c497d96c8313169c795bf3"
 ],
 "6063": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/meta.json",
  "847e3194b47f106f9bf2edc2916a6b6fe195e9974218b2ce7679f2a3344aca21"
 ],
 "6064": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/stdout.txt",
  "a21eb0d95f7fa9b39f5c8cfba8a18860885fc80d6c1e32b4ec950bcfae29e440"
 ],
 "6065": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6066": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/request.txt",
  "371e259060dc339657800e7852c4a5283d94c420410ec49b169cd9919b7f51ae"
 ],
 "6068": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/ready_n/records/first.txt",
  "4fe2e08583a37ab0cfd5f39bd03ac1e0793ab36c2a958555595903c3df07651d"
 ],
 "6071": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_JOINT_RUNTIME_29N.md",
  "d11f0eb5c638e27e96d554e89479dcf817c49edf630da1e8b2fd967041caeda9"
 ],
 "6072": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_JOINT_RUNTIME_29N.txt",
  "3213cd2605e72ea61c5117f7da9b4bf15c7edffe086a75249c78f29da1d4756c"
 ],
 "6073": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12829_10.4.42.241/meta.json",
  "224b2618e377273a7dd451f1ef110d5327e5052b651e3f59953463a0bf77f86d"
 ],
 "6074": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12829_10.4.42.241/stdout.txt",
  "c92f9004aef6432b513b443b4366fbd34f8b9b1b2ecd0c89305ecee58155d12e"
 ],
 "6075": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12829_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6076": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12829_10.4.42.241/request.txt",
  "d04d9e79b4e2bc2b57bb079ab92cbed9121953ae3598e7c79347533695031c65"
 ],
 "6077": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_member_r2.txt",
  "087480af403712a3b735fcfdde4dd0c51368758266cb9324503a3dad69943342"
 ],
 "6078": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/pre_scope_r2.txt",
  "f098316778f1ba4f85e122be8cc4ca12ef314397c61b45e4deb2fca0cd3ffe2a"
 ],
 "6079": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/receipt_extra_n.txt",
  "aa730bbdb5b52cff86ae78c514ba9adad3a3e69b2e121470c1f88fd7c7d34a3a"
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

for j in [6026,6029,6039,6045,6047,6049,6071,5962,6017,6019]:pair(j)
def receipt(base,n,src):
    m=json.loads(v[base])
    for key,exp in [('n',n),('host','10.4.42.241'),('rc',0),('request_sha256',pins[str(src)][1]),('stdout_sha256',pins[str(base+1)][1]),('stderr_sha256',sha(b''))]:
        check(key,m[key],exp)
    check('recorded script',v[base+3]==v[src],True)
    check('empty',v[base+2],'')
    print('TIMES',m['start'],m['end'])
    return v[base+1].strip()
e=json.loads(receipt(6063,12828,5971))
check('extra',e,dict(kind='P06_EXTRA_REASON_29N',reasons=dict(no_write_access=2),historical_match=False,independent_volume=False,quota_clearance=False,commitment_clearance=False,authorization=False))
expect=json.loads(next(t[8:] for t in v[6028].splitlines() if t.startswith('TARGETS ')))
check('count software',len(expect),15)
check('package only',all('/r3/bundle_s07/candidate_01/' in a and a.endswith('.py') for a,b in expect.values()),True)
check('07 version changed',[s.split()[1] for s in v[6028].splitlines() if 'versions different' in s],['mtr_binding'])
check('swap rejected',any(s.startswith('changed observed (5,') and 'path_change' in s for s in v[6077].splitlines()),True)
result=json.loads(receipt(6073,12829,6038))
for k,(a,h) in expect.items():check('checked sha '+k,result['hashes'][k]==h,True)
check('static only',result,dict(authorization=False,installation_verified=False,loaded=False,kind='P07_STATIC_ONLY',seed=20261007,hashes={k:b for k,(a,b) in expect.items()}))
z=json.loads(v[5941])
free=z['home']['upper_bytes']+z['evo']['upper_bytes']
check('total',free,361007357952)
check('deficit at snapshot',466392012930-free,105384654978)
check('cache space target','490014367744' in v[5962],True)
check('volume planning headroom bytes',512*(1<<30)-490014367744,59741446144)
check('P09 count',len(json.loads(v[5937])['entries']),56)
check('PC dependency first failed',"No module named 'scipy'" in v[6041],True)
check('PC new environment',v[6062].strip().splitlines()[-1],'PC ONLY READY')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
