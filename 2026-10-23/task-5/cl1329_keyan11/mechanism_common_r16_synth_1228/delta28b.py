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


import difflib
read(D/'CAUSE_28B.txt','55c56777e17e9c90e27312023cbc68b2c2536e8ef0afd2569082deb42822554b')
read(D/'DERIVE_28B.txt','96c6e4525fe9f49d830ea9400fa592b13f0a6a41ac234d0b74517b07a246c08d')
read(D/'records/locate28b.txt','02a2daa18b28b42885dc359375fd1c36a7a25bc8443c56fc7590af2f8826e2da')
read(D/'records/readback16.txt','211e2045ca86e67245626a6f40c22f2abd981975d43a20566a908026a0c8af9b')
before=D/'readback16.py'
after=D/'readback16_28b.py'
diff=D/'records/readback16_28b.diff'
orig=before.read_bytes()
ck('original',hashlib.sha256(orig).hexdigest(),'0d68f8ec7321641e5edfe7cada466946cdf7a0a4aecbce1946241117567a3d41')
old=b"'offmissing':m[:,5]*unit"
new=b"'offmissing':m[:,5]/den"
ck('target occurrence',orig.count(old),1)
ck('target physical line',old in orig.splitlines()[81],True)
out=orig.replace(old,new)
ck('changes',[i for i,(a,b) in enumerate(zip(orig.splitlines(),out.splitlines()),1) if a!=b],[82])
ck('undo exact',out.replace(new,old)==orig,True)
delta=''.join(difflib.unified_diff(orig.decode().splitlines(True),out.decode().splitlines(True),fromfile=before.name,tofile=after.name))
print(delta)
for f in (after,diff):ck('fresh '+f.name,f.exists(),False)
for f,b in ((diff,delta.encode()),(after,out)):
    with f.open('xb') as w:w.write(b)
    ck(f.name,hashlib.sha256(f.read_bytes()).hexdigest(),hashlib.sha256(b).hexdigest())
ck('untouched',before.read_bytes()==orig,True)
print('RESULT: PASS')
