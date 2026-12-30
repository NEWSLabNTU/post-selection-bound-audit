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
  "730": [
    "cl1329_keyan11\\b2_1226\\b2_item4b_01.py",
    "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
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
  "853": [
    "cl1329_keyan11\\four_tables_28g\\old_g.py",
    "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
  ],
  "854": [
    "cl1329_keyan11\\four_tables_28g\\cells_g.py",
    "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
  ],
  "855": [
    "cl1329_keyan11\\four_tables_28g\\additions_g.py",
    "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
  ],
  "856": [
    "cl1329_keyan11\\four_tables_28g\\job_g.py",
    "05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625"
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
  "879": [
    "cl1329_keyan11/four_tables_28g/receive_g.py",
    "3ba1a504891319447b0759a20edd6ed5cd0abe0ccee18bea74176ccf8c6b399a"
  ],
  "881": [
    "cl_mainline_coord_resume_20261226\\takeover\\MATCH_WF_SEED_BEFORE_28G.md",
    "f0ba711f42b250b4d69058ed803c4a0dc838f7673fb8fcc2494f1dfa4f965759"
  ],
  "882": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MATCH_WF_SEED_BEFORE_28G.txt",
    "ccb1997d183814046f9f768ddb5af5fddf03635cd958bfa06442ceeadc3688a8"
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

for i in [831,835,881]:pair(i)
ordinary(877)
def has(k,s):check('C'+str(k)+' '+s[:55],s in v[k],True)
for word in ['原种子整数','12 列依次为 S、CG、N6','未见原始目标','非自车','预记','未接站']:has(877,word)
for w in ['(main[i,0],arms[i,2],arms[i,1],arms[i,12])',"tuple(mapping[k] for k in self.ids)","pin=meta['bootstrap']['sha']"]:has(854,w)
has(730,"_, _, _, zv, _, _, _, _, _, wrows, arms, b7 = z")
has(856,"b.add('Wayformer',s,z[3],cells.wf(z))")
check('wf in-member identity direct first build',bool(re.search(r"\bz\[0\]",v[856]+v[854])),False)
has(855,"if m!='Wayformer':")
has(855,"source=own & (folds!=a)")
has(853,"for s,meta in use:")
has(863,"print('\\n[ssh_log] #%d host=%s rc=%s'")
has(879,r")\n\[ssh_log\] #")
has(879,"type(m['rc']) is int and m['rc']==0")
has(879,"stored==request or stored==request.replace")
has(879,"h(read_file(W))==WRAP")
has(879,pins["863"][1])
check('post',sha(script.read_bytes()),sys.argv[1])
