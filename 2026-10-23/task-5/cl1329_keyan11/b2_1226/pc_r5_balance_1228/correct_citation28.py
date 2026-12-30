from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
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
doc=pair(A/'RESOLVE_R5_ELEVEN_CITATION_20261228.md','8524036e16ee4214c7c8f5c49281118a80a3de441ff767f52b4de733d03ac4ea','baaacbd42a4846bac9a8b16f9eaf36d5b0002364ed23c110d80ca61c4218d989')

import difflib
index={int(l.split(' | ')[0][1:]):(T/l.split(' | ')[2][3:],l.split(' | ')[3]) for l in doc if ' | sha | ' in l}
ck('supplied bindings',sorted(index),[13,27,1800,2700,2797,2798,2870,2871,2872,2873,2874])
texts={i:read(p,h) for i,(p,h) in index.items()}
for i in (2797,2870):
    ck(str(i)+' receipt',texts[i+1][-1],'RESULT: PASS')
    ck(str(i)+' binding',texts[i+1][1],'draft sha256 after fill: '+index[i][1])
old=index[2873][0]
line='| 1 | 存位、重建、仅总数、缺证四路相符。增量抵消仍有出手位，单改证据或增量会错 | 5 | L5–19 |'
ck('L22',texts[2873][21],line)
ck('first refusal',[x for x in texts[2874] if x.startswith(('flags:','line 22:','RESULT:'))],
   ['flags: 1','line 22: expectation without claim tag: '+line,'RESULT: REFUSE'])
p,h=index[2872]
ck('original reference',[x for x in texts[2873] if x.startswith('C2817 | ')],
   ['C2817 | sha | T5\\'+str(p.relative_to(T))+' | '+h])
proof=texts[2872][4:19]
ck('L5..19 only P1',all(x.startswith('P1 ') for x in proof),True)
ck('positive lines',[i for i,x in enumerate(proof,5) if x.startswith('P1 positive observed')],[8])
ck('rejected lines',[i for i,x in enumerate(proof,5) if x.startswith('P1 reject only at')],[11,13,15,17,19])
ck('old terminal',texts[2872][-1],'exit observed 0 expected 0')
data=old.read_bytes()
ck('old bytes',hashlib.sha256(data).hexdigest(),index[2873][1])
parts=data.splitlines(keepends=True)
start=sum(map(len,parts[:21]))+len(line[:-2].encode())
tag=b' [C2817]'
new=data[:start]+tag+data[start:]
newpath=D/'REPORT_R5_ELEVEN_PC_20261228_r2.md'
diffpath=D/'records'/'citation28.diff'
for file in (newpath,newpath.with_name('CLAIMS_'+newpath.stem+'.txt'),diffpath):
    ck('unused '+file.name,file.exists(),False)
with newpath.open('xb') as f: f.write(new)
r=newpath.read_bytes()
ck('L22 only',[i for i,(x,y) in enumerate(zip(parts,r.splitlines(keepends=True)),1) if x!=y],[22])
ck('L22 r2',r.decode('utf-8-sig').splitlines()[21],line[:-2]+' [C2817] |')
ck('restoring original',r[:start]+r[start+len(tag):]==data,True)
diff=''.join(difflib.unified_diff(data.decode('utf-8-sig').splitlines(True),r.decode('utf-8-sig').splitlines(True),old.name,newpath.name,n=0))
with diffpath.open('xb') as f: f.write(diff.encode())
ck('diff exact',diffpath.read_bytes()==diff.encode(),True)
print(diff)
for f in (newpath,diffpath):
    print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
for i in (2872,2873,2874):
    f,h=index[i]
    ck('unchanged '+f.name,hashlib.sha256(f.read_bytes()).hexdigest(),h)
