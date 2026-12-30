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
 "3800": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3830": [
  "cl_mainline_coord_resume_20261226\\takeover\\ORDER_ONCE_BY_KEEPER_29B.md",
  "54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647"
 ],
 "3831": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt",
  "81093421e158868cb79d59b4f8a3f3a89509ec2952a0ca258764cbd16833c9f1"
 ],
 "3890": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/REPORT_A19_29B.md",
  "8523c0b850c38cec57117e2eb67716058865d74061ce8bc340271bf3f0081183"
 ],
 "3891": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/CLAIMS_REPORT_A19_29B.txt",
  "e7ceceb2d267af5a1b72c30a93c329df8b5d7a666ccb0f518a19d62edccb5381"
 ],
 "3892": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/a19_241_admin_read_once.sh",
  "26c8b7f397f2bef840173ef78400c6ff59045c3b7032eb759c7a43714305c775"
 ],
 "3893": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/records/synthetic_first.txt",
  "aa92b8bf07d22dc6a2675021df79888e9065a1110394f166f204da935ccb23cc"
 ],
 "3894": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/records/bash_syntax_first_failure.txt",
  "8c537551454caee2ab036658538a1b28e8c67edffd489fc4ac1e25999c28156f"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "3896": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/send_a19_29b_once.ps1",
  "117ef1f9c125bd1c4e4b34b04fa9be47cd7a74d3527526d59fffc4175eaedbd6"
 ],
 "3897": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/formal_serial_controller.py",
  "8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006"
 ],
 "3898": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py",
  "c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a"
 ],
 "3899": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/release.py",
  "eff5a314389f556c0b5c170df13d9a8495ea97ca6369108fe8335afc6d1c6e27"
 ],
 "3900": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/bash_syntax_29b.txt",
  "74c7af7e8dbdb9a54a2d189a9af0ad9433cbd9398d80c4eb805f052c6185542b"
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

for j in [3830]:pair(j)

check("draft refusal",v[3891].strip().splitlines()[-1],"RESULT: REFUSE")
check("line 29",pins['3892'][1] in v[3890].splitlines()[28],True)
check("retained MSYS fail","0xC0000022" in v[3894],True)
e=json.loads(v[3900])
check("syntax path",e["request"],pins["3892"])
check("syntax rc",e["result"]["exit_code"],0)
check("syntax output",e["result"]["output"],"")
r=[json.loads(z) for z in v[3893].splitlines() if z.strip()]
check("tests",len(r),8)
for z in r:check(z['case'],z['expected']==z['observed'],True)
for j in (3892,3895):check('sender pins '+str(j),pins[str(j)][1] in v[3896],True)
check('sole marker',v[3896].count('FileMode]::CreateNew'),1)
check('sole send',v[3896].count('python -IB $wrapper 10.4.42.241 --script $request --timeout 40'),1)
check('prior attempt',Path(pins['3892'][0]).parent.joinpath('records/PC_A19_29B_ATTEMPT.txt').exists(),False)
check('read script LF',b'\r' in Path(pins['3892'][0]).read_bytes(),False)
s=v[3892].split("<<'PY'\n")[1].rsplit('\nPY',1)[0]
check('forbidden calls',[n.func.attr for n in ast.walk(ast.parse(s)) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in ('write','remove','mkdir','system','connect','unlink','rename','listdir','scandir')],[])
check('admin-only',"('run/RELEASE.json', 'run/STATUS.json', *(f'seed/{s}/SHA256SUMS.txt' for s in SEEDS))" in s,True)
check('status to manifest',"products_sha256=sha256_file(mp)" in v[3898],True)
check('release code manifest',"'code_manifest_sha256'" in v[3899],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
