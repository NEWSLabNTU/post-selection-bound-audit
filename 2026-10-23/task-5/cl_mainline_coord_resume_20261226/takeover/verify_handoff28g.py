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
  "830": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/owner_28g.json",
    "31b63d4daaf216aafe7df69118657959d90471c9d0065d87b90d058cd17f0324"
  ],
  "831": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_THREE_WOMD_ORIGINAL_28G.md",
    "d0239b3a233f16962b1505a4d6035143b35b32855ab4ac0f1add960673192336"
  ],
  "832": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_THREE_WOMD_ORIGINAL_28G.txt",
    "19649cbf857e16f1502e340349500e5988f854fb8a150f7b75cbbd89f2c79001"
  ],
  "835": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WF_SCORED_SCHEMA_28G.md",
    "e19a6a91aec147b7bbb70c1d83e1253b03ce40ca39fd1ef9762b1dc19ccefde1"
  ],
  "836": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WF_SCORED_SCHEMA_28G.txt",
    "348971bcc54d14aff2722993c34db1d3d503df0c8615b1e2e1028f747aa4f8ea"
  ],
  "837": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AB_MENU_KEYS_28G.md",
    "377d944fec5d0a4e4b5b87c0bbfb64263baf6b657aa89ee9b964eb1fd0824ece"
  ],
  "838": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AB_MENU_KEYS_28G.txt",
    "ee3fad0c1082cf9df0e4fd2cf50bc4a3cf5f99a14d142d29c323013196c2d920"
  ],
  "839": [
    "cl_mainline_coord_resume_20261226\\takeover\\BRIDGE_AB_OLD_SUPPORT_28G.md",
    "3643535e6cb2fa3a9ec65ce8f917d9fe782196ea2fe4fca07943a0c5cf196e86"
  ],
  "840": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_BRIDGE_AB_OLD_SUPPORT_28G.txt",
    "c1544952e981f0686dfec226b08d12a9c3f70e6fd56e142ee8ac0b097f4de474"
  ],
  "844": [
    "cl_mainline_coord_resume_20261226\\takeover\\ab_menu_28g\\REPORT_AB_MENU_KEYS_28G.md",
    "05610cc759ddd92b8ca3a3fc6b85e57e59d0a12c8a49c6b5bfce5babdc42b10b"
  ],
  "845": [
    "cl_mainline_coord_resume_20261226\\takeover\\ab_menu_28g\\CLAIMS_REPORT_AB_MENU_KEYS_28G.txt",
    "67b79eb9910f95445eb17d472bf42bd521f45d418f4d2c06ed7f453cd0d9e9f2"
  ],
  "865": [
    "cl_mainline_coord_resume_20261226\\takeover\\REPAIR_PACK_COUNT_28G.md",
    "04ec91c78812e9cc259588273e43c4b1279cc2b0a03daa43e665197e3c723143"
  ],
  "866": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_REPAIR_PACK_COUNT_28G.txt",
    "567b5f6706de33d3269af5cf5c56dac56be13f47dbdd7a57ffad1339af279fe1"
  ],
  "877": [
    "cl1328_wf_origin/womd_schema_28g/HANDOFF_WF_SCORED_SCHEMA_28G.md",
    "0cda7e41d38c935f2f1b1cc6d0ac73d0eb220956d726f56c5f3e1f0afeecf1a5"
  ],
  "878": [
    "cl1328_wf_origin/womd_schema_28g/CLAIMS_HANDOFF_WF_SCORED_SCHEMA_28G.txt",
    "1b86cfa69b7ef6a5d7d7ac3bbc40441d667d02a839b4976c1297271da7c56ebb"
  ],
  "881": [
    "cl_mainline_coord_resume_20261226\\takeover\\MATCH_WF_SEED_BEFORE_28G.md",
    "f0ba711f42b250b4d69058ed803c4a0dc838f7673fb8fcc2494f1dfa4f965759"
  ],
  "882": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MATCH_WF_SEED_BEFORE_28G.txt",
    "ccb1997d183814046f9f768ddb5af5fddf03635cd958bfa06442ceeadc3688a8"
  ],
  "889": [
    "cl1329_keyan11/four_tables_28g/request28g_wf.sh",
    "ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"
  ],
  "892": [
    "cl1329_keyan11/four_tables_28g/receive_g_wf.py",
    "7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695"
  ],
  "900": [
    "cl_mainline_coord_resume_20261226\\takeover\\DECIDE_G_WF_PLAN_HEADER_28G.md",
    "7ae9c7028575ba9834840f921c0c7203f6d762062031cf68cc597c7dfadc6570"
  ],
  "901": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DECIDE_G_WF_PLAN_HEADER_28G.txt",
    "fd5405b853eb91b506d7550a95da9cf98b16d1f92c38e4d85ae0572d5a0d0aa9"
  ],
  "904": [
    "cl1329_keyan11/four_tables_28g/PLAN_G_WF_HEADER.md",
    "4f8cd5bd3c3ac06fa6b2d2a4d5a2318d22b7f83b1b8a8275fbd93f3a2249af02"
  ],
  "905": [
    "cl1329_keyan11/four_tables_28g/CLAIMS_PLAN_G_WF_HEADER.txt",
    "7fc966a465582e912ded632f6d2673cdb10aa8ad98b6c81ec583637112e5f0ed"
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
  "960": [
    "cl1329_keyan11/four_tables_28g/records/HANDOFF_G.md",
    "81d6ac0fa01fa371b27318612f4a5f4ba7d29853c4b2b42eea438a8a84995aa0"
  ],
  "961": [
    "cl1329_keyan11/four_tables_28g/records/CLAIMS_HANDOFF_G.txt",
    "3591bf3a6177e7230d4da7edf5e191afe192dbd21472e314cfbc5472ac2c829c"
  ],
  "962": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/route_28g.json",
    "4015ff50286f25ab5394b334ac5083a287b51eb999adffae2c9c3eb71293b889"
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


for i in [831,835,837,839,844,865,877,881,900,904,917,922,939,952,960]:pair(i)
rows=v[960].split(chr(96)*3+'claims')[1].split(chr(96)*3)[0].strip().splitlines()
check('handoff',len(rows),100)
check('claims gate',v[961].splitlines()[2],'claims: 100 (deferred to executor: 0)')
check('flags',v[961].strip().splitlines()[-2],'flags: 0')
check('no repeats',len(set(s.split(' | ')[0] for s in rows)),100)
raw=0
indirect={'C737','C944','C994'}
for j,line in enumerate(rows):
    ix,kind,file,h=line.split(' | ')
    check(ix+' type',kind,'sha')
    path=Path(file[3:])
    check(ix+' gate',v[961].splitlines()[3+j],ix+' sha '+str(path.absolute())+' expected '+h+' | observed '+h+' | MATCH')
    if ix in indirect:
        print('receipt only',ix,path.name)
    else:
        check(ix+' file',sha(path.read_bytes()),h)
        raw+=1
check('file reads',raw,97)
for key,ref in [('C932',889),('C933',892),('C979',951),('C993',955),('C960',917),('C970',922),('C980',939)]:
    check(key+' cross-link',[s.split(' | ')[-1] for s in rows if s.startswith(key+' | ')],[pins[str(ref)][1]])
roles=json.loads(v[962])
check('turns',[len(set(r['threadId'] for r in roles)),len(set(r['turnId'] for r in roles))],[3,7])
check('returned',all(r['status']=='completed' and r['end']>=r['start'] for r in roles),True)
check('post',sha(script.read_bytes()),sys.argv[1])
