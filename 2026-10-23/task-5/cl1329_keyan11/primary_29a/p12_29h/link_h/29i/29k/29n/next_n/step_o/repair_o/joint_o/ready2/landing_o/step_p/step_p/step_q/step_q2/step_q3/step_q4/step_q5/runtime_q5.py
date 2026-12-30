from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[19]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "7595": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q.py",
  "c5cce54414cd62178b81a87428b3c03da1c52b07aa1a47d572a5ef1449b8b51f"
 ],
 "7596": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q_test.txt",
  "f5ec4a4660136c58e7a7f23ee513488fca85bbaf80b6274f6818baeb556323ef"
 ],
 "7628": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q_test.py",
  "91e7e44fff26dcfe6c3dfff6580e93cb6f92d7ec084459e02d7becf95a655ecf"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import subprocess,shutil
for i in (7595,7628,7596):
    for n,l in enumerate(raw(i),1):
        if i==7628 and 76<=n<=95 or i==7595 and 251<=n<=270: print(i,n,l)
tool=shutil.which('py')
print('local python launcher',tool)
run=subprocess.run([tool,'-0p'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
print(run.stdout.decode('utf-8',errors='replace'))
ck('inventory exit',run.returncode,0)
print('RESULT: PASS')
