from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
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
 "3500": [
  "cl_mainline_coord_resume_20261226/takeover/P12_METER_FIRST_29K.md",
  "2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f"
 ],
 "3501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_METER_FIRST_29K.txt",
  "6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362"
 ],
 "3506": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/records/zero_k.txt",
  "dcbd5e64114bff82e4257a0e7b210b79411e04b74911039146157fae3dde6c91"
 ],
 "3518": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/gate_meter_k.txt",
  "a5af0682b95b1d7d5736f9f7d896bfc404c044b793b003d889d791563c47afc2"
 ],
 "3519": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "3520": [
  "cl_mainline_coord_resume_20261226/takeover/ab_evidence29k/records/first.txt",
  "3e177851e9ba18b6ed323996f39c0c97c15369270e757252c956a4ef64675051"
 ],
 "3521": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/HANDOFF_METER_29K.md",
  "6ab4b75c25e48d3c0ab222e8e9c9112fb79ed36abae35398ee610a074c85a0db"
 ]
}
def load(i):
    f,h=ref[str(i)]
    return read(T/f,h)
f,h=ref['3500']
lines=pair(T/f,h,ref['3501'][1])
for i,s in enumerate(lines,1):
    if s.startswith('3. '):print('section',i,s)
rel=load(3519)
for i,s in enumerate(rel,1):
    if i==1 or 'research-core' in s or 'research-analysis' in s: print('release',i,s)
import re
ab=load(3520)
print('admin rows',len(ab))
for i,s in enumerate(ab,1):
    s=re.sub(r'[a-fA-F0-9]{32,}', '<digest>',s)
    s=re.sub(r'(?:[A-Za-z]:)?[/\\][^\s]+','<path>',s)
    print('admin',i,s[:220])
log=load(3518)
for i,s in enumerate(log,1):
    if 'REFUSED' in s or 'flags:' in s or 'RESULT:' in s: print('gate',i,s.split('before reading')[0])
draft=load(3521)
for i,s in enumerate(draft,1):
    if '3297' in s or '3298' in s:print('first draft',i,s.split(' | sha |')[0])
p=D/'CLAIMS_HANDOFF_METER_29K.txt'
ck('first receipt exists',p.is_file(),True)
s=p.read_bytes()
print('first receipt SHA256',hashlib.sha256(s).hexdigest())
lines=s.decode('utf-8-sig').splitlines()
ck('first receipt binding',lines[1],'draft sha256 after fill: '+ref['3521'][1])
ck('first receipt preserved',lines[-1],'RESULT: REFUSE')
z=load(3506)
for i,s in enumerate(z,1):
    if s.startswith('SKILL.md observed '):
        print('previous skill observation',i,s)
        print('release rows same digest',[j for j,t in enumerate(rel,1) if s.split()[2] in t.lower()])
print('RESULT: PASS')
