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
old=["C1808 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_handover_1226_01\\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f","C1812 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\HANDOFF_CUSTODY_PC_20261227.md | c64b245ad5f1bc61af86e673df630cb70f268285e68d2ecd02305dd47a119769","C1814 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_ndp_first_binding_1227\\HANDOFF_NDP_FIRST_BINDING_PC_20261227.md | a3edc87c3987c263240ef1a98ee72253184fdb6ea88b756ebf00d1d543be3d5a","C1855 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md | 23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358","C13098 | sha | T5\\cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\k31_cl1027\\cl1257_main\\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e","C19 | sha | T5\\cl1329_keyan11\\b2_1226\\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"]
for row in old:
    k,_,name,h=row.split(' | ')
    pins[k]=(T/name[3:],h)
rows={s.split()[0]:checked(s.split()[0]) for s in old}
active=False
for i,s in enumerate(rows['C19'],1):
    if s.startswith('def '):active=bool(re.match('def (read_k31|read_ab_hist)\\(',s))
    if active or re.search(r'\bk31\b|ab_hist|label|history.only|header|time.step|FIELDNAMES',s,re.I):
        if not re.search(r'restricted|Dense|trace.cuts|MTR',s,re.I): print('C19',i,s)
for k in ('C1808','C1855','C1812','C1814'):
    for i,s in enumerate(rows[k],1):
        if re.search(r'dense|mtr|trace.cuts|restricted|private|混存|受限',s,re.I):continue
        if s.startswith('C') and ' | sha | ' in s:
            a,_,p,h=s.split(' | ')
            if p.lower().endswith('.py') and re.search('feature|history|cl1137|k31_a|prep|input|config|ledger|fold|writ|build|1137|cl279|reader',p,re.I) or (a=='C06' and k=='C1808'):
                print('index only',k,i,a,p,h)
        elif re.search(r'k31_a|FEATURES_WOMD_HISTORY|history.only|AB_HIST|K31_SHA|无标签',s,re.I):
            print('prior evidence',k,i,re.sub(r'\b[a-f0-9]{64}\b','<digest>',s)[:450])
print('Editor text diff only; no execution of the stored snippets')
import difflib
a,b=[(D/'records'/('editor_0%d.js.txt'%j)).read_text(encoding='utf8').splitlines() for j in (1,2)]
for s in difflib.unified_diff(a,b,fromfile='editor_01.js.txt',tofile='editor_02.js.txt',n=0,lineterm=''):print(s)
print('Only approved code and administrative indexes. Referenced inputs remain unopened.')
