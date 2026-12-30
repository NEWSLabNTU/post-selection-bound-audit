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
  "889": [
    "cl1329_keyan11/four_tables_28g/request28g_wf.sh",
    "ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"
  ],
  "951": [
    "cl1329_keyan11/four_tables_28g/receive_g_resume.py",
    "4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"
  ],
  "986": [
    "cl_mainline_coord_resume_20261226\\takeover\\RESUME_WOMD_THREE_ORIGINAL_28G_r2.md",
    "fec0de2f079b415c2fc307a1f44f5ff7cf5676330499eaa21a62ca2504c890c0"
  ],
  "987": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESUME_WOMD_THREE_ORIGINAL_28G_r2.txt",
    "d14a004b466cdcbe9a7e1cb59a093113720730a408457ade4addb910ae68766c"
  ],
  "989": [
    "cl1329_keyan11/four_tables_28g/records/resume01_zero.txt",
    "0b80964fe950fc17e2e41546a950fa7ef69aabbedf23e3678378fd268e691b0e"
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
  ],
  "995": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\check_intake_28g_resume.txt",
    "a93f0c4365e1e45202d1e7ebc90359730c111ece1baeee2d277f6666aee234e5"
  ],
  "997": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\check_result_28g_resume.txt",
    "f257202b806e738f0b7e34f75b963d993bbe4212d7c2505448b63d4de23be5ab"
  ],
  "998": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12762_10.4.42.241/meta.json",
    "599cd8a2608b32e1f8a6b8dca073e51bdfb8a8143c12728af12adfc7544cb4c5"
  ],
  "999": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12762_10.4.42.241/stdout.txt",
    "613c1f059f78cc834b713192fa1606fbed1a03847cf425615ddae09af0fc4711"
  ],
  "1000": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12762_10.4.42.241/stderr.txt",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  ],
  "1001": [
    "cl1329_keyan11/four_tables_28g/records/admin_g_resume.json",
    "11ae07e7a935cf9c0e28217443d4c31d28e6ee007640db1ba298461d6778b566"
  ],
  "1002": [
    "cl1329_keyan11/four_tables_28g/records/resume01_end.py",
    "cb6782c939de61c08bba10c9a63532d8aebc834eaebf49dd44f63f2e429e5b61"
  ],
  "1003": [
    "cl1329_keyan11/four_tables_28g/records/resume01_end.txt",
    "0198fe351fb2a7ec2e062dd248fd2b562f10fb6b99e582d851ccf89fd3b6cb68"
  ],
  "1004": [
    "cl1329_keyan11/four_tables_28g/records/resume01_call.json",
    "ac2cc8e441bb6ca1843e56ab7a01b25a8f62dba0657f0b45e64179df4ec9f068"
  ],
  "1005": [
    "cl1329_keyan11/four_tables_28g/records/resume01_scan.txt",
    "1c19c0b7709294273af9d3eb2358dd391a84538dca237de83f19d1596e2bb594"
  ],
  "1009": [
    "cl1329_keyan11/four_tables_28g/records/HANDOFF_W28G_RESUME01.md",
    "95d56c0762d32481e2046b78d49c048222da7f3c8d08d35c2789f4be897ba45f"
  ],
  "1010": [
    "cl1329_keyan11/four_tables_28g/records/CLAIMS_HANDOFF_W28G_RESUME01.txt",
    "23d8f94ec9a85db9d8302d009f630348ad2ac3d121593cc81f7ea1c96102ba53"
  ],
  "1011": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/route_resume_28g.json",
    "35fb2d35f7b4b82111cdead6802080c563a27511cff0a545624b40840bb27fad"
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


pair(986)
pair(1009)
rows=v[1009].split(chr(96)*3+'claims')[1].split(chr(96)*3)[0].strip().splitlines()
check('handoff',len(rows),40)
check('claims gate',v[1010].splitlines()[2],'claims: 40 (deferred to executor: 0)')
check('flags',v[1010].strip().splitlines()[-2],'flags: 0')
check('no repeats',len(set(s.split(' | ')[0] for s in rows)),40)
raw=0
for j,line in enumerate(rows):
    ix,kind,file,h=line.split(' | ')
    check(ix+' type',kind,'sha')
    path=Path(file[3:])
    check(ix+' gate',v[1010].splitlines()[3+j],ix+' sha '+str(path.absolute())+' expected '+h+' | observed '+h+' | MATCH')
    if ix=='C1120':
        check('receipt only',path.name,'resume01_session.json')
    else:
        check(ix+' file',sha(path.read_bytes()),h)
        raw+=1
check('file reads',raw,39)
route=json.loads(v[1011])
check('reported',route['status'],'completed')
check('signed dispatch',all(pins[str(i)][1] in route['order'] for i in [986,987,889,951]),True)
check('the four results',all(pins[str(i)][1] in route['delivery']['text'] for i in [1003,1005,1009,1010]),True)
terminal=json.loads(v[1004])
check('exact entry',terminal['cmd'],'python -IB -X utf8 cl1329_keyan11/four_tables_28g/receive_g_resume.py W28G-01 '+pins['889'][1])
steps=[terminal['initial']]+terminal['waits']
check('one pending process',all(t['session_id']==steps[0]['session_id'] and 'exit_code' not in t and t['output']=='' for t in steps[:-1]),True)
check('once completed',steps[-1]['exit_code'],0)
check('outer equals admin',json.loads(steps[-1]['output']),json.loads(v[1001]))
for i in [989,991,1003,1005]: check(str(i)+' complete',v[i].strip().splitlines()[-1],'exit observed 0 expected 0')
for i,n in [(993,51),(998,10),(999,1),(1000,0)]:check(str(i)+' lines',len(v[i].splitlines()),n)
check('workload','single ordinary wrapper invocation observed 1 expected 1' in v[1005],True)
check('logged authenticator','CATEGORY OVERALL_READ_BACK STORED' in v[997],True)
check('post',sha(script.read_bytes()),sys.argv[1])
