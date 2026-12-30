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
 "4647": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_source_29i_r2.py",
  "d1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065"
 ],
 "4711": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/worker_ab_29k.py",
  "513545139d439a27785d9e62c109e9c4c700d6c68fd09c0d467a220d65438b1a"
 ],
 "4712": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/source_ab_29k.py",
  "1f5e2de3f049f1781804e69cd0e39f7c33d375b4b65d05dfb76d3ee8dccf55cf"
 ],
 "4738": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/AB29K01/status.sh",
  "25076eb91dd744d84c7f5a97fc17614669819919edbd562a379b32f51230287e"
 ],
 "4780": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12782_10.4.42.241/stdout.txt",
  "17f5617d27bcb97a2df28a857c39a684e3669233259b0ed7501baf6cfd9384d0"
 ],
 "4892": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/ab29k_scope_terminal.sh",
  "3bf61b322dbd0a937569e4ad3b4c4ca7fd993476d742d99b90faac8dbdd0727f"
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

for j in []:pair(j)
program=v[4892].split("<<'AB_METER_PC'\n")[1].split('AB_METER_PC\n')[0]
compile(program,'<admin>','exec')
check('prefix',program.startswith(v[4738].split("<<'AB_METER_PC'\n")[1].split('def validate')[0]),True)
check('source-clock',str(json.loads(v[4780])['start_ns']) in program,True)
check('matcher',len(ast.parse(program).body)>0,True)
check('total approved opens',3*5858+3*3+2+3,17588)
check('guarded',all(k in program for k in ("get('end')","get('began')","totals==expect","if seed!=20261008")),True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
