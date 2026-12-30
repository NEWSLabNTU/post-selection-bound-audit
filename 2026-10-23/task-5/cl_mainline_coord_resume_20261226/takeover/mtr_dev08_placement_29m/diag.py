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
 "5547": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_dev08_placement_29m/test_placement.py",
  "fc1d586438ef68c0001792b16fd74918b88475c971a9bc9879ea09237bfcf90d"
 ],
 "5548": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/test_placement_29m.txt",
  "db733e93f35a7703e3f667ae40224d612c73b99044372bc508cf2c92a94ef9bc"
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
import tokenize,io
b=Path(pins['5547'][0]).read_bytes()
print(sys.version)
print('first error',v[5548])
print('encoding',tokenize.detect_encoding(io.BytesIO(b).readline))
print('actual line lengths',[(i,len(s))for i,s in enumerate(b.splitlines(),1) if len(s)>300])
s=b.splitlines()[71]
print('line72 actual',ascii(s))
print('raw offset slices',[(k,s[k-9:k+9]) for k in [250,254,255,256,510,511,512,1022,1023,1024]])
print('utf8',len(b.decode("utf-8")),len(s.decode("utf-8")))
print('grammar from complete text',ast.parse(b.decode("utf-8")).__class__.__name__)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
