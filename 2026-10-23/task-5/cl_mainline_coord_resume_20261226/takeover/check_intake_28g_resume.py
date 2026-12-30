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
  "759": [
    "cl1329_keyan11\\four_tables_28f\\table2.py",
    "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
  ],
  "795": [
    "cl1329_keyan11\\four_tables_28f\\extensions.py",
    "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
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
  "863": [
    "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
    "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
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
  "917": [
    "cl_mainline_coord_resume_20261226\\takeover\\RUN_WOMD_THREE_ORIGINAL_28G_r3.md",
    "9356a023383a3d2b392ca0d15c7e33335fb79ef1be700d4b80e016d02f24a94c"
  ],
  "918": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RUN_WOMD_THREE_ORIGINAL_28G_r3.txt",
    "8ec235829a69233cd5dcb844dec01ee3397200b55b3b017622fa096e3cefc8e4"
  ],
  "925": [
    "cl1329_keyan11/four_tables_28g/records/claimed_g.json",
    "f8091c79c9f79dd052dbd21103e660b062b08124744cf15d06f80535c8a2268e"
  ],
  "927": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/meta.json",
    "370a907cf84e21b12ac8c57f5225f08daa6ca2a29c5ba6b439c660c35b9dea27"
  ],
  "928": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/request.txt",
    "6f62a00953064ffa9feb3e610a2752019f66b2640620b4182f60009265073922"
  ],
  "951": [
    "cl1329_keyan11/four_tables_28g/receive_g_resume.py",
    "4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"
  ],
  "959": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\verify_resume28g.txt",
    "415b35edc72b52a994fe5b79bbc0887eb8a6941d1777ca283603a071afd856d9"
  ],
  "981": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/owner_resume_28g.json",
    "db2879aea43e2089ebc55017193b8341bb6ea229ef580c85bc155838b82e27fb"
  ],
  "983": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\pre_resume_28g.txt",
    "2052cc9845a4ddda8249d0babf52a822ebb89c4f754d14f1cc3ad0f94c69fc0b"
  ],
  "986": [
    "cl_mainline_coord_resume_20261226\\takeover\\RESUME_WOMD_THREE_ORIGINAL_28G_r2.md",
    "fec0de2f079b415c2fc307a1f44f5ff7cf5676330499eaa21a62ca2504c890c0"
  ],
  "987": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESUME_WOMD_THREE_ORIGINAL_28G_r2.txt",
    "d14a004b466cdcbe9a7e1cb59a093113720730a408457ade4addb910ae68766c"
  ],
  "988": [
    "cl1329_keyan11/four_tables_28g/records/resume01_zero.py",
    "deeffe8643c3a67fbac1d595273cf07c7eabd24756dd61ab9689428a35b41c1d"
  ],
  "989": [
    "cl1329_keyan11/four_tables_28g/records/resume01_zero.txt",
    "0b80964fe950fc17e2e41546a950fa7ef69aabbedf23e3678378fd268e691b0e"
  ],
  "990": [
    "cl1329_keyan11/four_tables_28g/records/resume01_before.py",
    "47f4bc499472a300dfa29228c8d2468d254ab44ca416c8a23e2283e1db694b76"
  ],
  "991": [
    "cl1329_keyan11/four_tables_28g/records/resume01_before.txt",
    "84a6a3462c89a7b1bf1694558bf6fb28f4c49c2e87798cd3580076ed99ff6626"
  ],
  "992": [
    "cl1329_keyan11/four_tables_28g/records/claimed_g_resume.json",
    "f8091c79c9f79dd052dbd21103e660b062b08124744cf15d06f80535c8a2268e"
  ],
  "993": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12762_10.4.42.241/request.txt",
    "6f62a00953064ffa9feb3e610a2752019f66b2640620b4182f60009265073922"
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


import datetime
pair(917)
pair(986)
for k in [988,990]:
    p=pins[str(k)][1]
    check('source and return '+str(k),v[k+1].rstrip().splitlines()[-3:],['RESULT: PASS','post observed '+p+' expected '+p,'exit observed 0 expected 0'])
execs=lambda k: [s for s in v[k].splitlines() if ' | exec | ' in s]
prior=execs(917)
new=execs(986)
check('count',len(new),9)
check('original station set',[s for s in new if not s.startswith('C951 ')],[s for s in prior if not s.startswith('C892 ')])
for s in new:
    k,_,path,h=s.split(' | ')
    check(k+' pinned',h,pins[k[1:]][1])
    check(k+' path',Path(path[3:])==Path(pins[k[1:]][0]),True)
job=v[889].split("<<'END_28G_PY'\n",1)[1].split('\nEND_28G_PY\n',1)[0]+'\n'
m=ast.literal_eval(ast.parse(job).body[0].value)
check('module count',len(m),6)
for (name,b,h),i in zip(m,[759,795,853,854,855,888]):
    check(name+' original',(sha(b),h),(pins[str(i)][1],pins[str(i)][1]))
check('same terminal request',v[993]==v[889]==v[928],True)
check('new local claim',json.loads(v[992]),dict(order='W28G-01',sha=pins["889"][1]))
check('prior local claim',v[925],v[992])
def file(k):return Path(pins[str(k)][0])
check('two distinct files',file(992).samefile(file(925)),False)
check('claim and request order',file(925).stat().st_ctime_ns<file(992).stat().st_ctime_ns<=file(993).stat().st_ctime_ns,True)
check('request time',0 <= file(993).stat().st_ctime-file(992).stat().st_ctime < 3600,True)
for i in (992,993):print('LOCAL',i,datetime.datetime.fromtimestamp(file(i).stat().st_ctime).astimezone().isoformat())
check('prior status',json.loads(v[927])['rc'],255)
check('post',sha(script.read_bytes()),sys.argv[1])
