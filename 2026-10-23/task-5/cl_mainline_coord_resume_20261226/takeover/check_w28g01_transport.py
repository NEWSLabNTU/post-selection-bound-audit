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
  "919": [
    "cl1329_keyan11/four_tables_28g/records/run_zero_g.txt",
    "fc0c222da47367974f1d4f0d00335c5593f2f8eb36ecff3a97880389364105ae"
  ],
  "920": [
    "cl1329_keyan11/four_tables_28g/records/before_once_g.txt",
    "6a418159f3db173b4fa66f91aee8b147b6564a249dcb104ed5dc31cde5915f4a"
  ],
  "921": [
    "cl1329_keyan11/four_tables_28g/records/once_permission_refusal_g.txt",
    "6a1b3ad81ba77d01041dbe3a16ea0540ad104f13fc98d01eb20127299a0fd319"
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


from datetime import datetime,timedelta
for i in [917,922,935]:pair(i)
for i in [919,920,924]:
    check('preflight '+str(i),v[i].splitlines()[-1],'exit observed 0 expected 0')
    check('unused '+str(i), all(s+' occupied observed False expected False' in v[i] for s in ['claimed_g.json','admin_g.json']),True)
check('permission failure before creation','you cannot ask for escalated permissions if the approval policy is Never' in v[921],True)
def read(i):return json.loads(v[i])
h=pins['889'][1]
check('claim',read(925),dict(order='W28G-01',sha=h))
pc=read(926)
check('caller',pc['cmd'],'python -IB -X utf8 cl1329_keyan11/four_tables_28g/receive_g_wf.py W28G-01 '+h)
check('pc status',(pc['final']['exit_code'],pc['final']['output'].strip()),(1,'W28G-01 HOLD'))
m=read(927)
check('wrapper',(m['n'],m['host'],m['rc']),(12758,'10.4.42.241',255))
check('timing',[m['start'],m['end']],['2026-12-28T15:34:24+08:00','2026-12-28T15:34:39+08:00'])
check('path bytes',Path(pins['928'][0]).read_bytes()==Path(pins['889'][0]).read_bytes().replace(b'\n',b'\r\n'),True)
check('request bound',m['request_sha256']==sha(v[928].encode())==h,True)
check('true streams',[m[k+'_sha256'] for k in ['stdout','stderr']],[pins['929'][1],pins['934'][1]])
check('no stdout',v[929],'')
check('connection phase',v[934].strip(),'ssh: connect to host 10.4.42.241 port 22: Connection timed out')
check('absence of adoption',Path(pins['925'][0]).with_name('admin_g.json').exists(),False)
check('wrapper static precedent',pins['863'][1] in v[935] and '--cmd "nvidia-smi --help >/dev/null" --timeout 40' in v[935],True)
check('post',sha(script.read_bytes()),sys.argv[1])
