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
 "5937": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/SOFTWARE56.json",
  "c66878293d1ef7678c6c39214decedcd4d8e33311f48401cab492d22113102c2"
 ],
 "6100": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/make_request.py",
  "df4000c7381f6b83ba97b221429eaf6c76c6630230eb4cdd7fa8ec6ba8584f52"
 ],
 "6101": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/put_software.py",
  "7d370ccabe4f1929f351608848cecc53a0c6d559b17b5f02d4498a756b0aa1f4"
 ],
 "6103": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/request_software.sh",
  "7490c6ba1b38106dd31fba80d3ae34ff82392f6ad348abcbcbd045db813fddbd"
 ],
 "6112": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/pre_init_p09_n.txt",
  "ee0c790f93c38739a9195bd0eadf59178e5d5f48e5a8545e4451dd50b2e87fff"
 ],
 "6113": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/desk_software.py",
  "001ea28bd7926d7d71919b1c10c8a92f6762df099f3e70735aa6f612f7d6a0df"
 ],
 "6127": [
  "cl_mainline_coord_resume_20261226\\takeover\\P09_SOFTWARE_29N_r4.md",
  "d84c7a3d720caf5a017d35c41b817529cc1b807598fefb0d64a1cc60b5d45b97"
 ],
 "6128": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_SOFTWARE_29N_r4.txt",
  "c57a53583ef4179151c1433aa0dbddfbb52fd33035bc3a71833fd4342e5293d4"
 ],
 "6130": [
  "cl_mainline_mtr_nuplan_heldout_20261225/SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md",
  "44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5"
 ],
 "6131": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.txt",
  "4e308f3dc508453b5b369f842a7b7c758f670fa5cf11038c16edf122a26def6d"
 ],
 "6132": [
  "cl_mainline_mtr_nuplan_heldout_20261225/SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md",
  "7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861"
 ],
 "6133": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt",
  "81934f938c483d6ebe93370fbd10e6089da39be46728b1b3bf5af44f26496cf5"
 ],
 "6134": [
  "cl_mainline_second_use_20261226/NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.md",
  "2bd514b205fd58b1e97e754ad6a9d6a0b3c1f0a2fe8e4729f69c0564bc1a29c5"
 ],
 "6135": [
  "cl_mainline_second_use_20261226/CLAIMS_NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.txt",
  "3f74cb1ae09957c30ae242c3d6f18e6578a2572d12a2576cab3a0052cface469"
 ],
 "6136": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/signed_heldout_29n.json",
  "30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a"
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
 "6140": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/HANDOFF_RUNTIME_N.md",
  "8bbf1826c9aa55429926132c484f8b7c7bb589d960f5d92810cdb2d3f36fb18a"
 ],
 "6141": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/CLAIMS_HANDOFF_RUNTIME_N.txt",
  "9e27405a405ea408f3c9a1d9fd199a3ca08c72f42f68153fc89fdfb43ba3e9cc"
 ],
 "6142": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/ready_n/HANDOFF_READY_08.md",
  "6c6649692f5ec5f573de232d1b836cdf259bd8236e5409cbc8ba40eb77fec91e"
 ],
 "6143": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/ready_n/CLAIMS_HANDOFF_READY_08.txt",
  "c34f499ee152464c37889e8450898c445cbd79c767a6680fa90a75c7ed8060ee"
 ],
 "6144": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/placement_n/PLACEMENT_CARD.md",
  "32e96fc8d7e6fe894889370ed10740380c6db8d71a0e0cbd41e486e9fcdc84ab"
 ],
 "6145": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/placement_n/CLAIMS_PLACEMENT_CARD.txt",
  "3f1d04c8418c16486981bcf39529bc7310b13992807a4d8f7c1f8a5afb6c1266"
 ],
 "6146": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/HANDOFF_P09_DIRECT_29N.md",
  "208165ee21931233ac7d5af52bab6d4429319c6963e6e73ae08553f2d760c532"
 ],
 "6147": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/CLAIMS_HANDOFF_P09_DIRECT_29N.txt",
  "35d0c053187894bdfbf0f187a698652cd5e947ae2fd58ec00138bcc710aac4bc"
 ],
 "6148": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "6149": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "6150": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/records/accepted.json",
  "af1673264813004e40db0fe253a1565cbb518a506e2f43954ce378940f941ee3"
 ],
 "6151": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/records/sentinel.json",
  "68dd34375b67df6cdd2c73a82552ae8914b726582fc8e902ebd46dea008dfbff"
 ],
 "6152": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12832_10.4.42.241/meta.json",
  "b1d5a727c44c1117e188243383d121faad1fbf392bcd8b09f54386ea377a400c"
 ],
 "6153": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12832_10.4.42.241/stdout.txt",
  "8f74fe5256adee54de18d280477359659e05971b07f0640ca11c0e52e3db3f68"
 ],
 "6154": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12832_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6155": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12832_10.4.42.241/request.txt",
  "b768341950fe1cc5cb9dc6a6871c7795168e75a2bcf1ba3684bffbd6a513644f"
 ],
 "6156": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/records/verify_runtime.txt",
  "d80aa2ff1f60741790ea0e4bcb52ef1df1a4540eba52b8499caf6e5cd6670031"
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

for j in [6127,6130,6132,6134,6137,6140,6142,6144,6146,6148]:pair(j)
def receipt(base,n,src):
    m=json.loads(v[base])
    for key,exp in [('n',n),('host','10.4.42.241'),('rc',0),('request_sha256',pins[str(src)][1]),('stdout_sha256',pins[str(base+1)][1]),('stderr_sha256',sha(b''))]:
        check(key,m[key],exp)
    check('recorded script',v[base+3]==v[src],True)
    check('empty',v[base+2],'')
    print('TIMES',m['start'],m['end'])
    return v[base+1].strip()
a=json.loads(receipt(6152,12832,6103))
check('terminal',a,dict(state='SOFTWARE_ONLY',count=56,packet_sha256='26b1f6aeb42f0f6e941e43becc244f64130cc799bce9d53fa434e856995d091e'))
q=json.loads(v[6150])
p=json.loads(v[6151])
for k,id in [('meta',6152),('order',6127),('claims',6128),('request_record',6155),('precheck',6151)]:
    check(k,q[k+'_sha256'],pins[str(id)][1])
for key,z in {**a,**json.loads(v[6152]),'wrapper_rc':0}.items():
    check('record '+key,q[key],z)
for key in ['n','host','order','claims_sha256','order_sha256','request_sha256','packet_sha256']:
    check('sentinel '+key,p[key],q[key])
check('two pages and note',all(pins[str(k)][1] in v[6136] for k in (6130,6132,6134)),True)
check('sample request',pins['6139'][1] in v[6137],True)
check('pretrial',pins['6156'][1] in v[6137],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
