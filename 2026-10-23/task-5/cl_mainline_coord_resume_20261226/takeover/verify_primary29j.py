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
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "4516": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/P06_OUTER_29I.sh",
  "ecac1d6bb6e00bc26b57cc259d5232e9f2d541f8fdccb12f31eeb6085da8539a"
 ],
 "4517": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/receive_outer.py",
  "8b0f3879a437c52111953e6dc3da3ea955f5ddf8b38f65aaa5dbaa51ab00ab1f"
 ],
 "4518": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/HANDOFF_P09_CRITICAL_29I.md",
  "dc5431f6f675fe77fb2e73165b0cbd467500178e6ff50d60a34a6c1696428b6a"
 ],
 "4519": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/CLAIMS_HANDOFF_P09_CRITICAL_29I.txt",
  "e3d15063af8203cc6c1876a6bcc31e475ee64409e192eaef41fe5fb3c303a36a"
 ],
 "4524": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/check_sup.txt",
  "702da5bd4c0b9758609b5180c04ba7e01bd91421446fef4a53cd783e79dfe7cc"
 ],
 "4525": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/probe_hook.txt",
  "9b50ad573c0bd9b1c7364ac7672a3b1c1c8fd52fe4aaf82795be9a0bb01c9ef7"
 ],
 "4526": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/runtime_open.tsv",
  "bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33"
 ],
 "4530": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_OUTER_ORDER_29I.md",
  "7cfded00510ae8edce235ebfdca58972e82fa3cae1bf9c4d71e17db6d642cf09"
 ],
 "4531": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_OUTER_ORDER_29I.txt",
  "c61324a8b501e206a2e79d3b437499f824d564178c318f9227e82d3126cf985e"
 ],
 "4532": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/HANDOFF_SUP_OPEN.md",
  "9a5c8e4998f2eaf6c33c9c48241c20c6a5525538bfaaf92ffd5b957a7ba2a473"
 ],
 "4533": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/CLAIMS_HANDOFF_SUP_OPEN.txt",
  "9aef29a6b9d10b82ff2fd806b15212c6e284f00ee84b3902a04a8c5dfc710428"
 ],
 "4534": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_c4513.py",
  "5000dfed05edad06883e5eff1b743b1b02624d8e900136ad22900451886467c5"
 ],
 "4535": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/records/c4513.txt",
  "ebdf971935b87d2fee00a29c6d35dcbca1cccba97af5fc9c2e5f10a35d1f7d4f"
 ],
 "4536": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/PLAN_OUTER_29I.md",
  "6e2cdf42c492f03f587e8a5e75d7a12661e59717719475badcbb85558d05106a"
 ],
 "4537": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_PLAN_OUTER_29I.txt",
  "fb08acd2048fac61050631dcacba10e1ee94a1faaf78a23fa36b253c315250de"
 ],
 "4538": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/accept_outer.txt",
  "465ad2a8db2e148c5e726d87884945a74c4cd20e3d9b500c1a547b47b086cd20"
 ],
 "4540": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/meta.json",
  "f35b67116e7854560f117bdb63182af027e19a8fe9628b4de0d7cee911c1a8fb"
 ],
 "4541": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/request.txt",
  "380980f8cdf8c1250a3b34719a6f3702361b2129a61fde42bf39b6aca73d7a0e"
 ],
 "4542": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/stdout.txt",
  "4c95abb28da9ad730e284198efc2625d6924fa16cc718edfc2bf124681d196e8"
 ],
 "4543": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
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
 "4554": [
  "cl_mainline_owner_20261227/OWNER_SIGN_SUPP04_R5_1027_20261229.txt",
  "3877ae7aa4517760a280385bb83c2982442b3049c71b732667641019915a0eaa"
 ],
 "4555": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl298_core.py",
  "9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"
 ],
 "4556": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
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
 "4560": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/HANDOFF_AB_C436_OWNER_OPEN_29I_R2.md",
  "4f0e8fcc4c9801ee4abd223330aebcb901a524a569be83bc6d0190ef11f277b8"
 ],
 "4561": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/CLAIMS_HANDOFF_AB_C436_OWNER_OPEN_29I_R2.txt",
  "3d9ea29f39f9c2bd20873493f9071c5e33b6a2709dd14e4c59ba663230af3050"
 ],
 "4562": [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
 ],
 "4563": [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 "4564": [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
 ],
 "4565": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_c436_owner_r2.py",
  "3ccc6ddeeadb747d71d5ba6b535a7b470cb40fac82cd10ec8280fa43f99e26c3"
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

for j in [4550,4552,4558,4560,4518,4532,4530,4536]:pair(j)
m=json.loads(v[4540])
check('n',m['n'],12775)
check('host',m['host'],'10.4.42.241')
check('time',m['end']>=m['start'] and m['start'].startswith('2026-12-29T') and m['end'].endswith('+08:00'), True)
check('metadata request',m['request_sha256'],pins['4516'][1])
check('logged request LF',sha(v[4541].encode()),pins['4516'][1])
for j,t in enumerate(('stdout_sha256','stderr_sha256')):check(t,m[t],pins[str(4542+j)][1])
print('SSH_RC',m['rc'],'expected 0 on success; classify on status and actual receipt')
print('stderr length',len(v[4543]),'expected 0 on success')
check('rc and empty',(m['rc'],v[4543]),(0,''))
z=json.loads(v[4542])
check('source state',(z['origin'],z['state']),('P06_29I_241_OUTER_118','SOURCE_BYTES'))
check('count',len(z['records']),4)
check('four records',all(len(r)==4 and type(r[2]) is int and r[2]>=0 and bool(re.fullmatch('[a-f0-9]{64}',r[3])) for r in z['records']),True)
check('parent',[x[:2] for x in z['records']],[[0,0],[1,1],[1,0],[1,0]])
check('preflight script',pins['4516'][1] in v[4538],True)
check('preflight cases','counts observed (22, 7, 8) expected (22, 7, 8)' in v[4538] and v[4538].strip().endswith('RESULT: PASS'),True)
check('owner authority','补充 04 第五版的签字条件已满足，按已签登记' in json.loads(v[4557])['user']['content'][0]['text'],True)
for k in [4552,4554,4555]:check('note C'+str(k),pins[str(k)][1] in v[4550],True)
for k in [4556,4562,4563,4564]:check('method C'+str(k),pins[str(k)][1] in v[4552],True)
check('signed bytes',pins['4552'][1] in v[4554],True)
check('cellwise','逐格读取由负责人批' in v[4556].splitlines()[168],True)
check('old keys','Z.all_keys(3)' in v[4555].splitlines()[159],True)
check('scope',pins['4513'][1] in v[4526] and pins['4513'][1] in v[4534] and pins['4513'][1] in v[4565],True)
check('rehearsal only',all('RESULT: PASS' in v[k] for k in [4524,4525,4535]),True)
check('formal binding',pins['4565'][1] in v[4560],True)
check('report contract',all(key in v[4513] for key in ('terminal','worker_exit','stages','sample_misses','unmeasured','failed_stages')),True)
check('reports',all(z in v[4524] for z in ("(0, 'ok')","(17, 'incomplete')","(0, 'incomplete')","(1, 'incomplete')")),True)
check('AB writes',all(k in v[4565] for k in ['START.json','OWNER_RETURN.json']),True)
check('counterexample', '73 expected 73' in v[4525],True)
check('P09 reader evidence','52 对观察值与预期相符' in v[4518],True)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
