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
  "831": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_THREE_WOMD_ORIGINAL_28G.md",
    "d0239b3a233f16962b1505a4d6035143b35b32855ab4ac0f1add960673192336"
  ],
  "832": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_THREE_WOMD_ORIGINAL_28G.txt",
    "19649cbf857e16f1502e340349500e5988f854fb8a150f7b75cbbd89f2c79001"
  ],
  "839": [
    "cl_mainline_coord_resume_20261226\\takeover\\BRIDGE_AB_OLD_SUPPORT_28G.md",
    "3643535e6cb2fa3a9ec65ce8f917d9fe782196ea2fe4fca07943a0c5cf196e86"
  ],
  "840": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_BRIDGE_AB_OLD_SUPPORT_28G.txt",
    "c1544952e981f0686dfec226b08d12a9c3f70e6fd56e142ee8ac0b097f4de474"
  ],
  "863": [
    "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
    "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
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
  "888": [
    "cl1329_keyan11/four_tables_28g/job_g_wf.py",
    "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
  ],
  "889": [
    "cl1329_keyan11/four_tables_28g/request28g_wf.sh",
    "ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"
  ],
  "892": [
    "cl1329_keyan11/four_tables_28g/receive_g_wf.py",
    "7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695"
  ],
  "893": [
    "cl1329_keyan11/four_tables_28g/check_g_wf.py",
    "6c9b3a07546f7621b553c7aab2a842404e36b1e57fead22af651be65f66f2f3f"
  ],
  "897": [
    "cl1329_keyan11/four_tables_28g/PLAN_G_WF.md",
    "4bc17895e180fc64b7db4b83abcef3dfbd72811571365008a42ecd42ae100417"
  ],
  "898": [
    "cl1329_keyan11/four_tables_28g/CLAIMS_PLAN_G_WF.txt",
    "9e0944c5a6cc93b237be76ef3d62ed911c3b9c4c323ef1b683cbe1c3d8980168"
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
  "906": [
    "cl1329_keyan11/four_tables_28g/records/check_g_wf.txt",
    "a04c1aabe71009f1fcf04457b2d609685da78525f3edac66cbcd1106a95e9e24"
  ],
  "907": [
    "cl1329_keyan11/four_tables_28g/records/plan_delta_g.txt",
    "e4ddd65434b1d4b5e2cc8b26099016a51f22cc4379eacfedbcaa6704d97b6070"
  ],
  "908": [
    "cl1329_keyan11/four_tables_28g/records/gate_plan_g_wf_header.txt",
    "7c5350c112c76be532daf8e3965bfd26fb6ba9180617d142c4809ac5b605e30c"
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


def ordinary(i):
    pair(i)
    claims=v[i].split(chr(96)*3+'claims')[-1].split(chr(96)*3)[0].strip().splitlines()
    check('all claims accounted '+str(i),len(claims),int(re.search(r'^claims: (\d+)',v[i+1],re.M)[1]))
    for row in claims:
        ix,kind,file,h=row.split(' | ')
        check(ix+' type',kind,'sha')
        if file.startswith(('T5\\','T5/')):file=file[3:]
        check(ix+' local SHA',sha(Path(file).read_bytes()),h)

for i in [831,839,877,881,900]:pair(i)
ordinary(904)
check('delta',v[904]==v[897].replace('单项变化与预期|','单项变化与预期 [C935][C1800]|'),True)
def logged(word):
    check('evidence '+word,word in v[906],True)
for word in ['pre observed '+pins['893'][1],'package observed '+pins['889'][1],
        'receive_g_wf.py observed '+pins['892'][1],"WF seed observed ('Stop', 'wf-seed')",
        "WF full observed ('Stop', 'wf-draw')","WF prefix observed ('Stop', 'wf-draw')",
        'one unconfirmed ego observed POOL_GAP','keep overall, no speed observed (True, False',
        "one contrast observed ('Stop', 'paired-check')","receipt station observed ('ValueError', 'identity')",
        'protected STORED observed','protected MISSING observed','not claimed observed False',
        'not received observed False','RESULT: PASS\npost observed '+pins['893'][1],'exit observed 0 expected 0']:
    logged(word)
req=v[889]
for node in ast.parse(v[863]).body:
    if isinstance(node,ast.Assign) and node.targets[0].id in ('DENY','RM'):
        check('text wrapper '+node.targets[0].id,re.findall(ast.literal_eval(node.value.args[0]),req),[])
p=Path(pins['892'][0]).parent/'records'
for base in ['claimed_g.json','admin_g.json']:
    check('prior to issue '+base,(p/base).exists(),False)
check('post',sha(script.read_bytes()),sys.argv[1])
