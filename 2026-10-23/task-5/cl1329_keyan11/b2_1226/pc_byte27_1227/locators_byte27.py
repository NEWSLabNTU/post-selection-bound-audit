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
old=["C1808 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_handover_1226_01\\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f","C1809 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_handover_1226_01\\CLAIMS_STEP1_WOMD_R5_20261226.txt | 783bea99242a19a63297bb0ef17e00c8b006c40123beafb26b8bb33c33a2619b","C1812 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\HANDOFF_CUSTODY_PC_20261227.md | c64b245ad5f1bc61af86e673df630cb70f268285e68d2ecd02305dd47a119769","C1814 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_ndp_first_binding_1227\\HANDOFF_NDP_FIRST_BINDING_PC_20261227.md | a3edc87c3987c263240ef1a98ee72253184fdb6ea88b756ebf00d1d543be3d5a","C1855 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md | 23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358","C1856 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\CLAIMS_HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.txt | 39404c34845d77ace4414c72caef5e519cef1f2461586b5843adeffce66f5285","C13098 | sha | T5\\cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\k31_cl1027\\cl1257_main\\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e","C18 | sha | T5\\cl1329_keyan11\\b2_1226\\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30","C19 | sha | T5\\cl1329_keyan11\\b2_1226\\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683","C07 | sha | T5\\cl1329_keyan11\\b2_1226\\look_i5_02_call01.txt | 1efc978ff56f38cbfde540a729b81e9fadeda876702d0cf2cdd8bc8cbdbfc60e","C09 | sha | T5\\cl1329_keyan11\\b2_1226\\look_i5_01_call01.txt | 459bf594ff4af2253793379b8bfae3173306772bc50ccce8bc612473640c6f07"]

for row in old:
    k,_,name,h=row.split(' | ')
    pins[k]=(T/name[3:],h)
rows={s.split()[0]:checked(s.split()[0]) for s in old}
for b,a in [('C1808','C1809'),('C1855','C1856')]:
    ck(a+' body',rows[a][1],'draft sha256 after fill: '+pins[b][1])
    ck(a+' tail',rows[a][-1],'RESULT: PASS')

exclude=re.compile(r'Dense|MTR|trace.cuts|private|受限|封存|真值|标签数值',re.I)
def clean(s):
    return re.sub(r'\b[a-f0-9]{64}\b','<full digest>',s)
for k,ii in [('C1808',[24,28,30,31,33,34,35,36,37,66,67,75]),('C1812',[22,23,24]),('C1814',[25,26])]:
    for i in ii:
        s=rows[k][i-1]
        if not exclude.search(s): print(k,i,clean(s))
for k in ['C1855','C18','C19','C13098']:
    for i,s in enumerate(rows[k],1):
        if s.startswith(chr(96)*3+'claims'): break
        if exclude.search(s) or s.startswith('C') and ' | sha | ' in s:continue
        if k=='C1855':
            if re.search('账本|配置|特征|折|供窗|清单|243',s):print(k,i,clean(s)[:650])
        elif re.search(r'ledger|fold|config|manifest|donor|feature|\.npz|\.npy|\.json|\.tsv|\.parquet|\.bin',s,re.I):
            if k=='C13098' or '/' in s or re.search(r'sha|hash|np\.load|load\(|\.(?:npy|npz|json|tsv)|^def ',s,re.I): print(k,i,clean(s.strip())[:275])
print('Historical records: names, labels of fields, digest positions only. No evaluation or lookup of the named inputs.')
for k,ii in [('C07',[2,3,9,10,35,36,37,38]),('C09',[2,3,4,82,83,84,112,114,116,123,128,133,137,138,139,140,141,142,143,144,145,188,190,191,192,194,195,196,197,198,199,201,202,203,204,205,206,208,209,210,213])]:
    for i in ii:
        s=rows[k][i-1]
        if exclude.search(s):continue
        tags=re.findall(r'\b[a-zA-Z][a-zA-Z0-9_.-]{1,50}\b',s)
        loc=re.findall(r'(?:/home/thsxw/|/mnt/|/usr/|/opt/)[\w.=/+-]+|[\w.-]+\.(?:py|json|sha256|lock|sh)\b',s)
        hh=[(m.start(),len(m[0])) for m in re.finditer(r'\b[a-f0-9]{8,64}\b',s) if re.search('[a-f]',m[0])]
        print(k,i,'prior reference only',loc[:10],'terms',tags[:35],'digest offsets and lengths',hh[:9])
print('Historical anchors only, no file from these lines opened.')
