from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[3]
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
def claims(rows):
    return {z[0]:(T/z[2][3:].replace(chr(92),'/'),z[3]) for r in rows if len(z:=r.split(' | '))==4 and z[1]=='sha' and z[2].startswith('T5'+chr(92))}

src=pair(A/'DISPATCH_R5_FOUR_CHECKS_SYNTH_PC_20261226.md','5dd2878eba0313ed91473656b368e535e47bc564d059d8e373ee2a9efe9d1648','0d60bbae296f7d4a4691a84668a1f9f6fbb3f786328cb6f0f5b5922a8dcfef15')
refs=claims(src)
print("First two records saved prior to reading L9. Retained in original location. Current directory",D)
old=T/'cl1329_keyan11/b2_1226/pc_r5_four_synth_1226_01'
read(old/'step0.py','c8871e8987b06007376d72d13955648ad4838eecb92e8f4dfdee24438e716aea')
read(old/'records/step0.txt','ae852c106c9d5b88497fd394300f27dc3ce82413a85321d9d82d2cf75ca346fc')
for ix,jx in (('C04','C05'),('C09',None),('C10',None),('C24','C25'),('C83','C84'),('C85','C86')):
    p,h=refs[ix]
    if jx is None:
        q=p.with_name('CLAIMS_'+p.stem+'.txt')
        ck('receipt '+q.name,q.is_file(),True)
        print('local receipt pin',q.name,hashlib.sha256(q.read_bytes()).hexdigest())
        rec=q.read_text(encoding='utf-8-sig').splitlines()
    else:
        rec=read(*refs[jx])
    ck('tail',rec[-1],'RESULT: PASS')
    ck('binding',rec[1],'draft sha256 after fill: '+h)
    body=read(p,h)
    print('paper',ix,'lines',len(body))
    if ix=='C83':
        tools=claims(body)
        for key,expect in zip(('C12','C13'),["784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"]):
            ck(key,tools[key][1],expect)
            read(*tools[key])
print('Observed agreement: C09 L23-25,36; C04 L11-14,19-24,28-37; C83 L24-27,35-41,45-52,57-83; C85 L8-12.')
print('Manual reading: 2/3 distinct fields and closed-window identities; 4 true bits at zero; 15 exhaustive minimum with both supports; no quantile interpolation authority. C10 L6 other properties only.')
print('C27 and C41 are outside the requested paper set. No downstream inputs followed.')
