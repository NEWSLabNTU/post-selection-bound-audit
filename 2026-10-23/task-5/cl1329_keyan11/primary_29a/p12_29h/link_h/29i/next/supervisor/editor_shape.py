from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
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
 "3415": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/editor_first.txt",
  "a018573e2712470745379d12e0ce68633f62926dbfcbe2d4eafc32008018204e"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

lines=raw(3415)
for line in lines:print(line)
for line in lines[-4:]:print(line,'present', (D/line).exists())
line=lines[7]
pos=line.find('wb')
print('around wb',[(c,ord(c)) for c in line[pos-4:pos+6]])
