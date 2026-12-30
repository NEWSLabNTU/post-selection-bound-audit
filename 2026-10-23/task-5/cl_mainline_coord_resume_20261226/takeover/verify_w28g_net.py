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
  "922": [
    "cl_mainline_coord_resume_20261226\\takeover\\DEFAULT_PERMISSION_W28G_01.md",
    "024996ca118b17039dec51bc6855ffb7982081a48c795ba84985557a7cee00db"
  ],
  "923": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DEFAULT_PERMISSION_W28G_01.txt",
    "79df2a0dac8de16b1a5e505a249b2399dcf480a3b03d14157b021bc376616fc7"
  ],
  "924": [
    "cl1329_keyan11/four_tables_28g/records/default_zero_g.txt",
    "bceece8b3be8987f431115af7fdfdb62824a4e94620685a56030ad9aa575ce2e"
  ],
  "925": [
    "cl1329_keyan11/four_tables_28g/records/claimed_g.json",
    "f8091c79c9f79dd052dbd21103e660b062b08124744cf15d06f80535c8a2268e"
  ],
  "926": [
    "cl1329_keyan11/four_tables_28g/records/ordinary_once_g.json",
    "67759cb9ebfdffa0dea0af5d4a7dcc674149278696a8dd84b718ad36befda6fe"
  ],
  "927": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/meta.json",
    "370a907cf84e21b12ac8c57f5225f08daa6ca2a29c5ba6b439c660c35b9dea27"
  ],
  "928": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/request.txt",
    "6f62a00953064ffa9feb3e610a2752019f66b2640620b4182f60009265073922"
  ],
  "929": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/stdout.txt",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  ],
  "934": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/stderr.txt",
    "bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8"
  ],
  "935": [
    "cl_mainline_coord_resume_20261226\\takeover\\VERIFY_241_TRANSPORT_ONLY_20261228.md",
    "f7d8e39288a6b455694c775909bdac09328a63952b8827577c95b094128af15d"
  ],
  "936": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_VERIFY_241_TRANSPORT_ONLY_20261228.txt",
    "392b6dcec43ca80de03baf919c18e51267822256865c4e0c83df1cea0e0aa556"
  ],
  "937": [
    "cl_mainline_coord_resume_20261226\\takeover\\check_w28g01_transport.py",
    "71cc90301d7bd2d12945aa1f54995fd754e4d0e868a11fb2337e35bc59e1dda2"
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
  "941": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12759_10.4.42.241/meta.json",
    "e82f5d93addefa2896800b1af53bbf3e07fc6eb886b21a66e4f0199e2897aa17"
  ],
  "942": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12759_10.4.42.241/request.txt",
    "50c6dc104d474a14ab597bd3274c5e0ad127c456a20f84b10e898780fca5da57"
  ],
  "943": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12759_10.4.42.241/stdout.txt",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  ],
  "944": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12759_10.4.42.241/stderr.txt",
    "bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8"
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


for k in (922,935,939):pair(k)
from datetime import datetime
m=json.loads(v[941])
check('meta number',Path(pins['941'][0]).parent.name,str(m['n'])+'_'+m['host'])
check('same original station',m['host']==json.loads(v[927])['host'],True)
check('new ordinal',m['n']>12758,True)
check('only help command',v[942],'nvidia-smi --help >/dev/null')
check('read-only #',v[942] in v[939],True)
for kind,k in [('request',942),('stdout',943),('stderr',944)]:
    check(kind+' recorded',m[kind+'_sha256'],pins[str(k)][1])
check('actual rc',m['rc'],255)
check('empty stdout',not v[943],True)
check('stderr',v[944],v[934])
a,b=[datetime.fromisoformat(m[k]) for k in ('start','end')]
check('timeline',datetime.fromisoformat(json.loads(v[927])['end']) < a <= b,True)
print('transport',a,b)
check('post',sha(script.read_bytes()),sys.argv[1])
