from pathlib import Path
import difflib, hashlib, re
D=Path(__file__).resolve().parents[1]
T=D.parents[1]
BASE=T/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/analysis_spec/REVIEWED_WOMD_ANALYSIS_SPEC_r2.md'
DRAFT=D/'DRAFT_CONTRACT_R3_20261212_r3b.md'
G=T/'cl1041_gate_contract_r3_draft3/GATE_CL1041_CONTRACT_R3_DRAFT3_r2.md'
OUT=D/'WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1041_R2.md'
DIFF=D/'DIFF_WOMD_CONTRACT_R2_TO_R3_CANDIDATE_CL1041_R2.diff'
SPEC=D/'R1_READER_SPEC_CANDIDATE_CL1041_R2.md'
def get(p,h):
    a=p.read_bytes()
    assert hashlib.sha256(a).hexdigest()==h,p
    return a.decode('utf8').splitlines(keepends=True)
def write(p,s):
    with p.open('xb') as f:f.write(s.encode('utf8'))
    print(p,hashlib.sha256(p.read_bytes()).hexdigest(),sep='\n')
def receipt(p,h):
    r=p.with_name('CLAIMS_'+p.stem+'.txt').read_text(encoding='utf8').splitlines()
    assert r[1]=='draft sha256 after fill: '+h and r[-1]=='RESULT: PASS', p
gh='dc35885aea096d2ae9815ac9563f16018b41c9e07faa67e95b8823b1b10684c7'
dh='6dd20ff86357e5b6e1108c2109a8e3b81e0fc961615cc301088a3e553637ba0f'
get(G,gh);receipt(G,gh)
r=get(BASE,'59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10')
s=get(DRAFT,dh);receipt(DRAFT,dh)
def L(n):return s[n-1]
def S(a,b):return ''.join(s[a-1:b])
def norm(s):return s.replace('\u2019',"'")
def rep(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b)
changes={1:rep(L(55),'contract \u2014 r3','contract \u2014 r3 candidate (CL1041)'),
         **{i:L(j) for i,j in [(56,83),(59,99),(67,117),(68,131),(69,154),(70,170),(71,184),(72,198),(90,246),(92,260),(93,266),(96,280)]}}
t3=norm(L(227))
t3=rep(t3,'logged. [C219] Score only','logged [C219]. Score only')
t3=rep(t3,'depend on those products. It follows','depend on those products [C219]. It follows')
t3=rep(t3,'. [C66] Cross-seed quantities use saved authorized scalars only;', '. Cross-seed quantities use saved authorized scalars only [C66];')
t4=norm(L(228))
t4=rep(t4,'. [C66] All three reads','. All three reads')
t4=rep(t4,'frame-level error vectors;','frame-level error vectors [C66];')
t4=rep(t4,'never reopens truth. One run','never reopens truth [C66]. One run')
# The two template paragraphs are placed immediately after the K table, before other prose.
after={4:'Kind: version-page\n',8:'\n'+norm(L(69)),79:L(138)+'\n'+S(140,141)+'\n'+S(203,208)+'\n',
       81:S(221,224)+norm(S(225,226))+t3+t4+'\n'+S(232,233)+'\n'}
tag=re.compile(r'^([CN]\d+) \|')
draft={tag.match(x)[1]:x for x in s if tag.match(x)}
i=next(i for i,x in enumerate(r) if x=='\x60\x60\x60claims\n')
j=next(j for j,x in enumerate(r[i+1:],i+1) if x=='\x60\x60\x60\n')
doc=''.join(changes.get(n,base)+after.get(n,'') for n,base in enumerate(r[:j],1))
preserved={tag.match(x)[1] for x in r[i+1:j] if tag.match(x)}
used=set(re.findall(r'\[([CN]\d+)\]',doc))-preserved
extra=(set('C'+str(n) for n in range(55,104))&set(draft)) | used
assert 'C222' not in extra and extra<=set(draft)
doc+=''.join(x for x in s if tag.match(x) and tag.match(x)[1] in extra)+''.join(r[j:])
r1=rep(S(291,297),'不等曲线、不含 O，按登记照旧算读法及其候选数匹配版 [C60][C02][C216]。','不等曲线、不含 O，按登记照旧算读法及其候选数匹配版 [C60][C02][C216]。噪声入口写出扰动账本上的场景键、动作键和逐动作 ADE 标量，供第 1a 步跨种子取数，不写真值坐标 [C225][C226]。')
head='# CL1041 R1 reader specification companion candidate\n\nTier 1 - Text specification; any correction remains documentary [N01].\nAction: none\nKind: version-page\n\n'+L(289)+'\n'+r1
keys=set(re.findall(r'\[([CN]\d+)\]',head))
r1claims=[x for x in s if tag.match(x) and tag.match(x)[1] in keys]
r1claims=[x for x in r1claims if not x.startswith('N01 |')]
r1claims+=['N01 | nocode | Candidate specification, not an execution or access order.\n',
           'C225 | line | T5\\cl428_womd_addendum04_freeze\\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 217 | contains "将选定的原动作以同一身份在 B 的 ε 扰动账本上兑现"\n',
           'C226 | line | T5\\cl428_womd_addendum04_freeze\\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "写出获准的场景键、动作键与逐动作 ADE 标量"\n']
assert all(not p.exists() for p in (OUT,DIFF,SPEC))
write(OUT,doc)
write(DIFF,''.join(difflib.unified_diff(r,doc.splitlines(keepends=True),fromfile=BASE.name,tofile=OUT.name)))
write(SPEC,head+'\n\x60\x60\x60claims\n'+''.join(r1claims)+'\x60\x60\x60\n')
