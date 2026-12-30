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
 "5115": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/admin_29b/HANDOFF_29B.md",
  "6bd8547e7f7df0ad2916138d7aa23e8955895c2160f52b79ef0bf4492fe264af"
 ],
 "5116": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/admin_29b/CLAIMS_HANDOFF_29B.txt",
  "13c09b7a3b347ae0c1c85248d5ec26a5c1cef88787595af254575c9ad4e21d3c"
 ],
 "5152": [
  "cl_mainline_coord_resume_20261226\\takeover\\prereq_29l.py",
  "7eb32b41b2db4c844098a9511aa2441cfea614a058610af34ecd1b10ca65efec"
 ],
 "5153": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/prereq_29l.txt",
  "b5d324942526b3b510f3fdeb618b67782772e1f4b6593624802da34b113ae82f"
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
print('raw literal keys and loop',list(ast.literal_eval(v[5152].split('pins=',1)[1].split('\nv={}',1)[0])),[s for s in v[5152].splitlines() if s.startswith('for j in [')])
print('initial console',v[5153].splitlines()[-1])
print('raw receipt',v[5116].splitlines()[:2],v[5116].splitlines()[-1])
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
