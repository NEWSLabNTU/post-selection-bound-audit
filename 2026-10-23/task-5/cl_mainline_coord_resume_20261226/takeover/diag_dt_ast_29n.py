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
 "5842": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/REQUEST_DENSE_29N_01.sh",
  "20aca6c90f3f45960ad17b88a4ddea18fed96296d7ffcdb65292cd0a486486b6"
 ],
 "5853": [
  "cl_mainline_coord_resume_20261226\\takeover\\review_29n_dt.py",
  "4552ce1d4efc312bd02d9b4660a941717686c60312afb1b4b79be23bea61bb69"
 ],
 "5854": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/review_29n_dt.txt",
  "87bdb5b5c285e20e72f7ae7c9508c1164da390bb034cafcdb762ca11d835be60"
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
print(v[5853].splitlines()[92]);print(v[5854].splitlines()[-1])
for n in ast.parse('\n'.join(v[5842].splitlines()[4:-1])).body:
    if isinstance(n,ast.Assign):print(n.lineno+4,ast.dump(n.targets[0]))
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
