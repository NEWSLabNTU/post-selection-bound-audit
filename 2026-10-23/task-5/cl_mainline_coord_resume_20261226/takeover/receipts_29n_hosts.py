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
 "5933": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/parent29n2.sh",
  "788c8769e2281fa0174f27e02ec0e0e87c3b3d8e77d0e37978cca02d2ebaac75"
 ],
 "5944": [
  "cl_mainline_coord_resume_20261226\\takeover\\P09_HOST_OBSERVE_29N.md",
  "899c2b1434f30fc03da39f7b671d0ce19fb14fad83d038ae77e3d004892d8126"
 ],
 "5945": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_HOST_OBSERVE_29N.txt",
  "9947bcd9c887b55bec2c55cd06d32c690f11a25c72d7de403fe04c69ef8d8031"
 ],
 "5951": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/REQUEST_241_NDP_ADMIN.sh",
  "34fa55a99f61002d80669e6d8207c9e9fff25a656c9068c4edd75835ec3bed93"
 ],
 "5954": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_NDP_ADMIN_ORDER_29N.md",
  "c5654cc2c16fd4b6d2a61e180a07a35cf6faea03259927a269e4ade98308a92c"
 ],
 "5955": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_NDP_ADMIN_ORDER_29N.txt",
  "8506b7461e36302ecdd79525be0e0cc6a80415f1b12e2937a6bf911e0201579c"
 ],
 "5956": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/HANDOFF_P09_BIND_29N2.md",
  "5ea7e2598b9ff245db49ccda2144225a6a3588f13989646b2c4ff3341813f2af"
 ],
 "5957": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/CLAIMS_HANDOFF_P09_BIND_29N2.txt",
  "ce24c6353f31ef20198b69e85a9f88505c5d85ca23faab464acc34c07268d8e8"
 ],
 "5962": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/WORKSPACE_29N.md",
  "ba581b92880a4e7f096b65eeff67ee8f6da7256dafea603edf41dae2df8a1e3e"
 ],
 "5963": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/CLAIMS_WORKSPACE_29N.txt",
  "a894ddc851baa9d421217c9628de3e186a02a3f5d21a31daf1ec27db10fdacc6"
 ],
 "5976": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/EXTRA_HANDOFF_29N.md",
  "3845bf7e84564df13e6fd168f7af9db7d4f5cbab701b21ba787a735d3e3f8835"
 ],
 "5977": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/CLAIMS_EXTRA_HANDOFF_29N.txt",
  "96c58e0b7e9a6a1af2d4446e585d830cd841e65d8791d0ca0a61785e14048b10"
 ],
 "5978": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_FIT_AND_DEV08_ISSUER_29N.md",
  "2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"
 ],
 "5979": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt",
  "4ca85cc50a57406325c9cb1fcb8cefae00995209e5592079f34b4b432d795221"
 ],
 "5985": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_EXTRA_29N_ORDER_r3.md",
  "539d5f954e8040e9edf8de2e38ad9704754bc423185b68f2497a74382d25f9a9"
 ],
 "5986": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_EXTRA_29N_ORDER_r3.txt",
  "5c810071668ab54d3d35c98c1867cdb6981c54ec52ad749da70865aa00afe46d"
 ],
 "5987": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12824_10.4.42.241/meta.json",
  "39aee6954d10b55527c738c0d959652c8fcc73f0508339d85a6211688774ea57"
 ],
 "5988": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12824_10.4.42.241/stdout.txt",
  "5c0b5059eebc3cde9448552bd5b493702048acfcf12f25f79123e98270f2aeaf"
 ],
 "5989": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12824_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5990": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12824_10.4.42.241/request.txt",
  "74ba58bcb9a2bc5ee8c42b1ea964a5934983ab066971570cfb399323489a6b2b"
 ],
 "5991": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12825_10.4.42.241/meta.json",
  "4da76d7cb6e03a2bd80e882f17b77fe6b36c30793c2ad210663d56d9de55f35f"
 ],
 "5992": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12825_10.4.42.241/stdout.txt",
  "c2f16221a21a852651003facdbdde2a506f2d0fbc1b478db2eb5c00e82032764"
 ],
 "5993": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12825_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5994": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12825_10.4.42.241/request.txt",
  "b1c4c48550d35a4edf653d7479b5480f5019771f59bb8d33028a38547aabe4ea"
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

for j in [5944,5954,5956,5962,5976,5978,5985]:pair(j)
def receipt(base,n,src):
    m=json.loads(v[base])
    for key,exp in [('n',n),('host','10.4.42.241'),('rc',0),('request_sha256',pins[str(src)][1]),('stdout_sha256',pins[str(base+1)][1]),('stderr_sha256',sha(b''))]:
        check(key,m[key],exp)
    check('recorded script',v[base+3]==v[src],True)
    check('empty',v[base+2],'')
    print('TIMES',m['start'],m['end'])
    return v[base+1].strip()
x=json.loads(receipt(5987,12824,5933))
check('root',x['absent'],True)
check('parent',x['owned_wx'],True)
check('parent identity',x['parent'],[2065,33751041])
check('interpreter version',x['version'],[3,10,22])
check('interpreter identity',x['sha256'],'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
check('observed',x['state'],'OBSERVED_ONLY')
check('ndp references and stat',receipt(5991,12825,5951),"NDP_ADMIN_ONLY pair=2 seeds=3 metadata=9")
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
