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
doc=pair(A/'PREP_CARDS_AND_NONLABEL_ID_20261227.md','7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2','c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22')
import re,json
pins={k:(T/path[3:],h) for k,_,path,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
def checked(k):
    path,h=pins[k]
    ck('present '+k,path.is_file(),True)
    data=path.read_bytes()
    ck(k+' identity',hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig').splitlines()
old=["C1808 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_handover_1226_01\\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f","C13098 | sha | T5\\cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\k31_cl1027\\cl1257_main\\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e","C19 | sha | T5\\cl1329_keyan11\\b2_1226\\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683","C09 | sha | T5\\cl1329_keyan11\\b2_1226\\look_i5_01_call01.txt | 459bf594ff4af2253793379b8bfae3173306772bc50ccce8bc612473640c6f07"]
for row in old:
    k,_,name,h=row.split(' | ')
    pins[k]=(T/name[3:],h)
rows={s.split()[0]:checked(s.split()[0]) for s in old}
for k,ranges in [('C19',[(108,113),(638,704),(1058,1080)]),('C13098',[(50,83),(112,121)])]:
    for i,s in enumerate(rows[k],1):
        if not (any(a<=i<=b for a,b in ranges) or re.search(r'\b(?:K31|K31_SHA|AB_HIST|AB_HIST_SHA)\b',s)):continue
        if re.search(r'private|restricted|MTR|Dense|trace.cuts',s,re.I): continue
        print(k,i,s)
for k,index in [('C1808',[35,36,37]),('C09',[83,82,84])]:
    for i in index:
        s=rows[k][i-1]
        print(k,i,'ledger locator only',re.findall(r'/(?:mnt|home)/[a-zA-Z0-9_\-./]+/predictions\.sqlite',s),'full hex count',len(re.findall(r'\b[0-9a-f]{64}\b',s)))
for i,s in enumerate(rows['C1808'],1):
    if re.search(r'K31|FEATURES_WOMD_HISTORY|AB_HIST|k31_a\b|2decaf62|速度表',s,re.I) and not re.search(r'受限|MTR|Dense|trace.cuts|truth|封存',s,re.I):
        print('C1808',i,'identity anchors',re.findall(r'K31|FEATURES_WOMD_HISTORY|AB_HIST|k31_a\b|2decaf62|速度表|\[C\d+\]',s,re.I))
print('No live input opened. Prior identifiers are not themselves current proofs.')
