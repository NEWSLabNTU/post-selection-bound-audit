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
 "4473": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/stdout.txt",
  "3103ec2c80254754bd377cfcb3edb41c848de36061537d92736a14254b064c5b"
 ],
 "4518": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/HANDOFF_P09_CRITICAL_29I.md",
  "dc5431f6f675fe77fb2e73165b0cbd467500178e6ff50d60a34a6c1696428b6a"
 ],
 "4519": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/CLAIMS_HANDOFF_P09_CRITICAL_29I.txt",
  "e3d15063af8203cc6c1876a6bcc31e475ee64409e192eaef41fe5fb3c303a36a"
 ],
 "4530": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_OUTER_ORDER_29I.md",
  "7cfded00510ae8edce235ebfdca58972e82fa3cae1bf9c4d71e17db6d642cf09"
 ],
 "4531": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_OUTER_ORDER_29I.txt",
  "c61324a8b501e206a2e79d3b437499f824d564178c318f9227e82d3126cf985e"
 ],
 "4540": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/meta.json",
  "f35b67116e7854560f117bdb63182af027e19a8fe9628b4de0d7cee911c1a8fb"
 ],
 "4542": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/stdout.txt",
  "4c95abb28da9ad730e284198efc2625d6924fa16cc718edfc2bf124681d196e8"
 ],
 "4550": [
  "cl_mainline_second_use_20261226/NOTE_TO_COORDINATOR_SUPP04_AND_SPEED_20261229.md",
  "3f21254d7968936abd2bb0611b8641bc3346ac274bf3483f3e1fa179ba43f43d"
 ],
 "4551": [
  "cl_mainline_second_use_20261226/CLAIMS_NOTE_TO_COORDINATOR_SUPP04_AND_SPEED_20261229_2.txt",
  "1f82fb8ac651788e33858ae3c43f275bf4ab80eba246c4d2e94259bfc3027aea"
 ],
 "4552": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md",
  "35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a"
 ],
 "4553": [
  "cl_mainline_second_use_20261226/CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES_3.txt",
  "741197ef000c82d973465190a104a09b3f5efbc13e6736aae7231a732192f214"
 ],
 "4557": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_29j.json",
  "b8102c2b05939e8f2653d6db2542d852df6c44804cb83ab60ed0a309c6e142f8"
 ],
 "4558": [
  "cl_mainline_coord_resume_20261226\\takeover\\SIGNED_AND_DISPATCH_SUPP04_29J.md",
  "c9edde327972d67b5f479399d332366f293476e56cd49ce18125847917548658"
 ],
 "4559": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_SIGNED_AND_DISPATCH_SUPP04_29J.txt",
  "b230c8ad3ab3653148a37384c6a087b62b5b05bf74408ff0f78bd19aecde7b62"
 ],
 "4570": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/runtime/HANDOFF_P09_RUNTIME_29I.md",
  "20b56cc00f09ea078dff0d6190fc393af8783d766bfb1fb1a2c83537fbe2652a"
 ],
 "4571": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/runtime/CLAIMS_HANDOFF_P09_RUNTIME_29I.txt",
  "a2e1542063c8c6bc1a5999acc821a87d9163aec0e81d3b18b59142c197e22dce"
 ],
 "4572": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/HANDOFF_OWNER_NEXT_29I.md",
  "1a9dba707ed1b0ed9704da62574f10450d6e56c8686102b59bdf15604c6f3bf9"
 ],
 "4573": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/CLAIMS_HANDOFF_OWNER_NEXT_29I.txt",
  "1286ae801a46bcb2783ad51b7204c4fb156a500d9fa56bfe792aad80912ebfaf"
 ],
 "4576": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_PER_CELL_29J_r3.md",
  "4304ce4fb78103de7761f95b12bdb7ac6ffa235e7bf4ca9e02f3777006562bfd"
 ],
 "4577": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_PER_CELL_29J_r3.txt",
  "c0d8903e9b139a714a6d20b1002cd610d5e7c508a1bbe6383fbde92048e04437"
 ],
 "4610": [
  "cl_mainline_coord_resume_20261226\\takeover\\budget29j/desk29j.py",
  "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
 ],
 "4611": [
  "cl_mainline_coord_resume_20261226\\takeover\\budget29j/check29j.py",
  "1301ad62dc1cd87c3f8fd40ff18254a975ac5d45eadffbd712672c969cf452f4"
 ],
 "4612": [
  "cl_mainline_coord_resume_20261226\\takeover\\budget29j/PLAN.txt",
  "d8fa6ed1f868ce6a514dd4375e52ea4cc0824feb9d3bfde3ad18f46fbded8a76"
 ],
 "4613": [
  "cl_mainline_coord_resume_20261226\\takeover\\budget29j/records/PRE.txt",
  "78307352747e32a37b5bbe9f949ec7e27d6750dc9888f755fc7f24bc5f19eb8f"
 ],
 "4614": [
  "cl_mainline_coord_resume_20261226\\takeover\\budget29j/records/first.txt",
  "15cdd387c2f423770e021a11f91abe3b0ad7db173239243d8a446cffeeaf5923"
 ],
 "4615": [
  "cl_mainline_coord_resume_20261226\\takeover\\budget29j/records/step.txt",
  "9e1084563825998d3e392fc5673cab1b3d27da3170fdd3f2a8e8eb364a4cc0a1"
 ],
 "4616": [
  "cl_mainline_coord_resume_20261226\\takeover\\budget29j/records/desk.diff",
  "406e3741ab35c892e8c62e443b69c86dba1616c79e6dffb95b943f78237686a9"
 ],
 "4617": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/HANDOFF_P06_OUTER_29I.md",
  "6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d"
 ],
 "4618": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_HANDOFF_P06_OUTER_29I.txt",
  "114c8cb451922e7f8fb175e112209660efefbc08ece255d0964eb4c43d50cc20"
 ],
 "4621": [
  "cl_mainline_coord_resume_20261226\\takeover\\budget29j/records/audit.txt",
  "8bd011087c2e132fe46e1c2df22597529106bca8b7f15fa6b51e4fc8596a4d3f"
 ],
 "4622": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "4623": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_VOLUME_ORDER_29J.txt",
  "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
 ],
 "4624": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/runtime/producer29i.py",
  "ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4"
 ],
 "4625": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/runtime/records/first.txt",
  "dc7eb27bf8d22ccc3aa3654db63602799e380d1ab9b02e1f4be8cfbb2c3de5b1"
 ],
 "4626": [
  "cl_mainline_coord_resume_20261226\\takeover\\P09_ENDPOINTS_29J.md",
  "7bd627ae2da17daa26db511337fbb61b826ecf4fcffaf33a59906204adcaf936"
 ],
 "4627": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_ENDPOINTS_29J.txt",
  "8c9b7983911cf169a6bb74345d6bda5525eb14ab0ece56b9e07807f8de58f276"
 ],
 "4628": [
  "cl1328_wf_origin/admin_29b/29i/RECEIPT_A21_SLOT_29I_r2.md",
  "bc5deb5cc2b3667c33d43e0e5ee412b5dbc58b29c10d9afad8d91110b8d95526"
 ],
 "4629": [
  "cl1328_wf_origin/admin_29b/29i/CLAIMS_RECEIPT_A21_SLOT_29I_r2.txt",
  "49c411bc0377033ac79cb8742f653986ab20860edd53c7a9737d1e952d3a5b2d"
 ],
 "4630": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_STATUS_29I_r3.md",
  "bdc2774b9bc03b0cf3c81b698f03eec6220f23f38b323f9ee8ba621aff100d8d"
 ],
 "4631": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_STATUS_29I_r3.txt",
  "70541d0e6c1f3a22f5730de6f0149197cb33eeefd5696cbb8c3974c3be79e601"
 ],
 "4632": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/records/first_stop_29j.json",
  "32a5e677bf7242d2e326ba793eea852bf50125714b28b2e494e976ea910dc972"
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

for j in [4530,4550,4552,4558,4570,4572,4576,4622,4626,4628,4630,4518,4617]:pair(j)
q=json.loads(v[4473])['packet']['body']
x,y=q['rounds']
elapsed=y['at_ns']-x['at_ns']
check('time ns',elapsed,1002247295)
for k,z in (('home',194055577600),('evo',166962868224)):
 a,b=x['parents'][k], y['parents'][k]
 check('free '+k,b['f_bavail']*b['f_frsize'],z)
 check('sectors '+k,b['write_sectors']-a['write_sectors'],0)
 check('headroom before unknown '+k,z-(2**26 if k=='home' else 0)-100*10**9,93988468736 if k=='home' else 66962868224)
 check('rate example '+k,'one sector over '+k+' observed rate.'+k+' expected rate.'+k in v[4614], True)
for n in [268435456,31788548096,21289803776]:
 check('net floor '+str(n),max(100*10**9,((3*n+10**10-1)//10**10)*10**10,n+66*10**9),10**11)
check('below by 1',v[4614].count('under by one'),8)
check('rc0','rc=0' in v[4615],True)
check('desk self-review','PC_REVIEW_ONLY' in v[4610] and 'owner still mandatory observed owner expected owner' in v[4614],True)
check('producer artifacts',all(pins[str(i)][1] in v[4570] for i in [4624,4625]) and v[4625].strip().endswith('RESULT: PASS'),True)
check('outer real rc',json.loads(v[4540])['rc'],0)
check('scope',json.loads(v[4542])['state'],'SOURCE_BYTES')
check('four',len(json.loads(v[4542])['records']),4)
check('signed version',pins['4552'][1],'35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a')
check('director note',pins['4550'][1],'3f21254d7968936abd2bb0611b8641bc3346ac274bf3483f3e1fa179ba43f43d')
check('registered',pins['4552'][1] in v[4558] and '第一格齐即单独报' in v[4576],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
