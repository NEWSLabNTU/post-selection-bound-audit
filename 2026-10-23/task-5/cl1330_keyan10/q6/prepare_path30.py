"""Bind the additional Q6 launcher into an independent desktop command. Static files only."""
import ast,base64,difflib,hashlib,os
from pathlib import Path
d=Path(__file__).resolve().parent
q=d.parents[1]/'cl1330_hp_origin/site30'
p=q/'path_delta30_r2'
H=lambda b:hashlib.sha256(b).hexdigest()
def check(f,h):
    b=f.read_bytes()
    if H(b)!=h:raise ValueError(f.name)
    return b
def save(name,b):
    compile(b,name,'exec')
    with (d/name).open('xb') as f:
        if f.write(b)!=len(b):raise IOError(name)
        f.flush()
        os.fsync(f.fileno())
    print(name,H(b))
    return H(b)
pin='174e69a3495724af7508a39a3e6001eb3d745f112ea921d85416ff93301550e9'
server=check(p/'dispatch_path30.py',pin)
base=check(q/'dispatch30.py','5fbc4f0847c827752c2738c31458fa4d1c3a132a7edd6c6f0c73debe0dbbb676')
observer=check(q/'observer30.py','38e792a0c0108fae6e1bc33d9449e52dae929c82604f0da4454255a11b638472')
method=observer[observer.index(b'    def authorize_single_launch'):observer.index(b'    def private_console')]
added=b"""    class ReaderPathProof(Proof):
        def original_environment(self):
            env=super().original_environment()
            env['PATH']=str(SITE/'reader_env/bin')+':'+env['PATH']
            return env
"""+b''.join(b'    '+x for x in method.splitlines(keepends=True)).replace(b'caller dispatch30.py ',b'caller dispatch_path30.py ')
if base.replace(b"OUT/'dispatch30.py'",b"OUT/'dispatch_path30.py'").replace(b'    proof=Proof(',added+b'    proof=ReaderPathProof(')!=server:raise ValueError('unexpected change')
src=check(p/'install_path30.src','8a28779731a72d1c97309e210a70394afea2b26659bab15f0fb0f4948df3cd94')
script=check(p/'install_path30.sh','03513254845263b49a7e54f6dea20782084f1994208f27b0c877003f4a575a18')
if src.replace(b'__LAUNCHER__',base64.b64encode(server))!=script:raise ValueError('install')
compile(server,'launcher','exec')
print('launcher, original observer and installer match',pin)
old='5938057948c863b40eb706fe3b5a23f226442836e8b54f9dee530f4eabfdb687'
v=check(d/'verify_cold30.py',old)
c=check(d/'dispatch_pc30.py','fa9eea4d3e76fdf16f5e19f476f7481702e833d867dd1d81c6c547cf7fc6dcd5').decode()
v2=save('verify_cold30_r2.py',v.rstrip(b'\n')+("\nread(S/'outer/dispatch_path30.py','"+pin+"')\n").encode())
for a,b in [("D/'verify_cold30.py','"+old+"'","D/'verify_cold30_r2.py','"+v2+"'"),("OUTER+'/dispatch30.py'","OUTER+'/dispatch_path30.py'"),("Path(__file__).resolve(),U/'exchange30.py'","Path(__file__).resolve(),D/'verify_cold30_r2.py',Q/'site30/path_delta30_r2/dispatch_path30.py',U/'exchange30.py'")]:
    if c.count(a)!=1:raise ValueError(a)
    c=c.replace(a,b)
save('dispatch_pc30_r2.py',c.encode())
