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
  "863": [
    "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
    "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
  ],
  "889": [
    "cl1329_keyan11/four_tables_28g/request28g_wf.sh",
    "ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"
  ],
  "892": [
    "cl1329_keyan11/four_tables_28g/receive_g_wf.py",
    "7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695"
  ],
  "917": [
    "cl_mainline_coord_resume_20261226\\takeover\\RUN_WOMD_THREE_ORIGINAL_28G_r3.md",
    "9356a023383a3d2b392ca0d15c7e33335fb79ef1be700d4b80e016d02f24a94c"
  ],
  "918": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RUN_WOMD_THREE_ORIGINAL_28G_r3.txt",
    "8ec235829a69233cd5dcb844dec01ee3397200b55b3b017622fa096e3cefc8e4"
  ],
  "922": [
    "cl_mainline_coord_resume_20261226\\takeover\\DEFAULT_PERMISSION_W28G_01.md",
    "024996ca118b17039dec51bc6855ffb7982081a48c795ba84985557a7cee00db"
  ],
  "923": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DEFAULT_PERMISSION_W28G_01.txt",
    "79df2a0dac8de16b1a5e505a249b2399dcf480a3b03d14157b021bc376616fc7"
  ],
  "925": [
    "cl1329_keyan11/four_tables_28g/records/claimed_g.json",
    "f8091c79c9f79dd052dbd21103e660b062b08124744cf15d06f80535c8a2268e"
  ],
  "927": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/meta.json",
    "370a907cf84e21b12ac8c57f5225f08daa6ca2a29c5ba6b439c660c35b9dea27"
  ],
  "938": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\check_w28g01_transport.txt",
    "5295366c62413ae9873630cc11f47a80cdffd270be9b0bfe903f08a8b3ad5881"
  ],
  "939": [
    "cl_mainline_coord_resume_20261226\\takeover\\W28G_NET01_AND_LOCAL_RECOVERY.md",
    "a8d5eaf2718857820e1c990ec2f4551cba847ea2e930c85b1fa7d24101352492"
  ],
  "940": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_W28G_NET01_AND_LOCAL_RECOVERY.txt",
    "f26bb7174b3ced81d9bde9a8e155823be97d4d1b3f458b560421dd14faabefc8"
  ],
  "951": [
    "cl1329_keyan11/four_tables_28g/receive_g_resume.py",
    "4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"
  ],
  "952": [
    "cl1329_keyan11/four_tables_28g/records/PLAN_RESUME_G.md",
    "898e0f0e49cb4a292d5fad9e2f9b3847d8dd7af8ae1309c5e1195597ef309502"
  ],
  "953": [
    "cl1329_keyan11/four_tables_28g/records/CLAIMS_PLAN_RESUME_G.txt",
    "0a3381a6247e604fa078200a99fd1a47dac5d8b7bf7b45509fda7510bc6a757f"
  ],
  "955": [
    "cl1329_keyan11/four_tables_28g/records/test_resume_g.txt",
    "49e8ab03107ff04a2bd6319845263b24a686d1be6451d8aa0ef9a05ce5107226"
  ],
  "959": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\verify_resume28g.txt",
    "415b35edc72b52a994fe5b79bbc0887eb8a6941d1777ca283603a071afd856d9"
  ],
  "960": [
    "cl1329_keyan11/four_tables_28g/records/HANDOFF_G.md",
    "81d6ac0fa01fa371b27318612f4a5f4ba7d29853c4b2b42eea438a8a84995aa0"
  ],
  "961": [
    "cl1329_keyan11/four_tables_28g/records/CLAIMS_HANDOFF_G.txt",
    "3591bf3a6177e7230d4da7edf5e191afe192dbd21472e314cfbc5472ac2c829c"
  ],
  "972": [
    "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_WOMD_TABLES_AND_TRANSPORT_28G_r3.md",
    "9491d46103ddf9dd588c8946f7c8ff7d78d7007a0dfa9236fdc4f50b96418789"
  ],
  "973": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_WOMD_TABLES_AND_TRANSPORT_28G_r3.txt",
    "5879e744c3e56fe65878d535037d329c87ecbafbfb2b345d1dc7e09b3bcc95ea"
  ],
  "974": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12761_10.4.42.241/meta.json",
    "ed03371eb4c65bbf2d303bda66e1725d1ad5fabd5915d716770834d06b85c69b"
  ],
  "975": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12761_10.4.42.241/request.txt",
    "50c6dc104d474a14ab597bd3274c5e0ad127c456a20f84b10e898780fca5da57"
  ],
  "976": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12761_10.4.42.241/stdout.txt",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  ],
  "977": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12761_10.4.42.241/stderr.txt",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  ],
  "978": [
    "cl1329_keyan11/four_tables_28g/records/net_both_vpn_after.txt",
    "c22251a690d6fa4275f504babeea9d32d8c8aa20aa02dae23382d2aebe351ccb"
  ],
  "979": [
    "cl1329_keyan11/four_tables_28g/records/net_both_vpn_call.json",
    "863e4071852fbc26f46cee74e763d519a7252c77cfb17a27dd9fca5f67cbd532"
  ],
  "980": [
    "cl1329_keyan11/four_tables_28g/records/net_after_vpn_after.txt",
    "b5dedef72a713f4e7d42c665cabe1f84a4685978099a2852d94c05c240a8979c"
  ],
  "981": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/owner_resume_28g.json",
    "db2879aea43e2089ebc55017193b8341bb6ea229ef580c85bc155838b82e27fb"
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


for i in [917,922,939,952,960,972]:pair(i)
for q in json.loads(v[981]):
    check('owner',q['request']['content'][0]['text'],'现在再试一下 241 能不能连上，通了就通知统筹接续原计算。')
    check('admin',q['status'],'completed')
m=json.loads(v[974])
check('actual metadata',[m[k] for k in ['host','n','rc','start','end']],['10.4.42.241',12761,0,'2026-12-28T15:51:45+08:00','2026-12-28T15:51:48+08:00'])
for i,k in enumerate(('request','stdout','stderr'),975):check('bind '+k,m[k+'_sha256'],pins[str(i)][1])
check('only help',[v[975],v[976],v[977]],['nvidia-smi --help >/dev/null','',''])
check('real wrapper',json.loads(v[979])['r']['exit_code'],0)
check('passed','RESULT: PASS' in v[978],True)
check('prior help timed out',"('10.4.42.241', 12760, 255)" in v[980],True)
check('sole prior attempt',json.loads(v[927])['rc'],255)
check('claim',json.loads(v[925]),dict(order="W28G-01",sha=pins['889'][1]))
r=Path(pins["925"][0]).parent
for f in ["admin_g.json","admin_g_resume.json","claimed_g_resume.json"]:check('free '+f,(r/f).exists(),False)
check('resume',v[951]==v[892].replace('records/admin_g.json','records/admin_g_resume.json').replace('records/claimed_g.json','records/claimed_g_resume.json'),True)
check('post',sha(script.read_bytes()),sys.argv[1])
