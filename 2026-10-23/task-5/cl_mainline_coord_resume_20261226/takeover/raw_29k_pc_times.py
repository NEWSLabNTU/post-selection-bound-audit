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
 "4780": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12782_10.4.42.241/stdout.txt",
  "17f5617d27bcb97a2df28a857c39a684e3669233259b0ed7501baf6cfd9384d0"
 ],
 "4881": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12788_10.4.42.241/stdout.txt",
  "4b48ae4593065350125a9445e99a71eedcc1a7f7febde97595330d2bdf7f95ee"
 ],
 "5044": [
  "cl_mainline_coord_resume_20261226\\takeover\\collect_29k_time.py",
  "b5ae1119deeb8ea5191a3d26906e1b4cfde50878081ed124a7cab2ac8774b493"
 ],
 "5046": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/test_29k_collector.txt",
  "c6a94586fa778f46eddd70e1d673048a362156d0b97908712a9b62a5fb73541b"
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
for n in (4780,4881):
 print('raw first status line',n,v[n].strip())
for line in v[5044].splitlines():
 if '"start":' in line:print('PC literal',line)
print('first test final line',v[5046].splitlines()[-1])
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
