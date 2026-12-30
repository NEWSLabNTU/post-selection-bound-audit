from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)


import subprocess,sys
R=D/'records'
p=R/'first16.txt'
expect={"exact16.py":"377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc","book16.py":"6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83","account16.py":"0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde","oracle16.py":"e39ec44a650abb231fb5b3dba0d3de2b9866f98c0fcd8ce78e74aea54558e791","accept16.py":"2c512d7752283bfae11fa8337933849d9b1556e276b6f4744d156acb266ec484","PLAN_R16.tsv":"bff20f9d4651d4e005b12690642d667ed84628bdc33cbb00be2cec1c590d9097"}
for k,v in expect.items():read(D/k,v)
print('first output',p,flush=True)
with p.open('xb') as f:
    run=subprocess.run([sys.executable,'-I','-B','-X','utf8','-u','accept16.py'],cwd=D,stdout=f,stderr=subprocess.STDOUT)
for k,v in expect.items():read(D/k,v)
lines=p.read_bytes()
print('first SHA256',hashlib.sha256(lines).hexdigest(),flush=True)
print(lines.decode('utf8',errors='replace')[-1800:],flush=True)
ck('exit of accept16',run.returncode,0)
ck('tail',lines.decode('utf8').splitlines()[-1],'RESULT: PASS')
