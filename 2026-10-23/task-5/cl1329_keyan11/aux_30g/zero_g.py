from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "9000": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_PRODUCE_30G.md",
  "5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2"
 ],
 "9001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_PRODUCE_30G.txt",
  "2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])
import re
doc=verified(9000,9001)
for n,s in enumerate(doc,1):
    if ' | sha | ' in s:
        k,_,p,h=s.split(' | ')
        print('id',k,Path(p).name if p.endswith(('.py','.md','.txt','.tsv','.ps1','.sh')) else 'other')
    elif ' | ' in s and s.startswith('C'):print('other',n,s.split()[0])
    else:print('order',n,re.sub(r'(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|\b[a-f0-9]{40,}\b','<held>',s))
for l in raw(7012):print("discipline",l)
for row in raw(7013):
    if not row.strip():continue
    key,h=row.split()
    if key in ('research-core','research-analysis'):
        read(Path('C:/Users/12254/.codex/skills')/key/'SKILL.md',h)
        print('version',key,h)
print('RESULT: PASS')
