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
 "5396": [
  "cl1329_keyan11/aux_30d/ports_d.py",
  "7f91576e4ea43bcd2d9a9ee12e701feb7471c342bc9fb46edb8ce1bb7b3ecd44"
 ],
 "5397": [
  "cl1329_keyan11/aux_30d/records/ports_d.txt",
  "d9e21b93b4be3d5290cbdaf05ca3426baaed8d04cebdef5cc0b9bb9bcb54858e"
 ],
 "8275": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/HANDOFF_AB_Q7_r2.md",
  "bd51a318a296693c18ec722f212ca0d41aaa164be004626c0046837d16ce5936"
 ],
 "8277": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/HANDOFF_A04_29Q7.md",
  "9ea34013d067bc965d869410a2b979319653b461bc471524d47a8b84c97c6dd7"
 ],
 "8281": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_NEXT_29Q7.md",
  "9db761439fcf47f4a6c25e135e0c031294374426a0d6af38b0020c03a0c6ea41"
 ],
 "8283": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A24_29M.md",
  "2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

for n in (8275,8277,8281,8283):
    for l in raw(n):
        if ' | sha | ' in l and l.startswith('C'):
            tag,kind,p,h=l.split(' | ')
            print('prefix',n,tag,repr(p[:8]))
            if (n,tag.lstrip('C0')) in ((8275,'5'),(8275,'7'),(8281,'7820'),(8281,'7824')):print('original',n,l)
for l in raw(5396):
    if 'v[2]' in l or 'same handoff' in l:print('parser',l)
for l in raw(5397):
    if l.startswith(('bind 7820 ','bind 8605 ','same handoff','exit ')):print('original output',l)
