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
old=["C13098 | sha | T5\\cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\k31_cl1027\\cl1257_main\\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e","C19 | sha | T5\\cl1329_keyan11\\b2_1226\\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683","C25 | sha | T5\\cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6","C06 | sha | T5\\cl1329_keyan11\\b2_1226\\deliv3\\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt | ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3"]
for row in old:
    k,_,name,h=row.split(' | ')
    pins[k]=(T/name[3:],h)
lines=checked('C06')
ck('previous claims text scope',lines[-1],'RESULT: PASS')
for i,s in enumerate(lines,1):
    if re.search('dense|trace.cuts|restricted|mtr|sealed|holdout|private',s,re.I): continue
    if re.search(r'\.py\b|feature|k31_a|cl1137|cl279|ledger|243\b',s,re.I):
        print('C06',i,'existing software index terms only',re.findall(r'[A-Za-z0-9_.-]+\.py\b|feature|k31_a|cl1137|cl279|ledger|243\b',s,re.I))
for k in ['C19','C25','C13098']:
    p=pins[k][0].parent
    if not p.is_symlink() and p.is_dir():
        print('local same directory only',k,'filter *.py',sorted(t.name for t in p.glob('*.py') if not t.is_symlink() and re.search('feature|history|roster|cl279|ledger|k31|config|build|prep|1137|write|input|fold|243|cl1257',t.name,re.I) and not re.search('dense|mtr|trace|private|seal|label|truth',t.name,re.I)))
for k in ['C19','C25']:
    rr=checked(k)
    for i,s in enumerate(rr,1):
        if re.search('dense|trace.cuts|restricted|mtr|sealed|holdout|private',s,re.I):continue
        if k=='C19' and (i<=65 and re.search('histor|feature|speed|label|annotation|K31|truth|input|column',s,re.I) or i in [1053,1054,1055,1056,1057,1058,1081,1082,1083,1084,1085,1086,1087,1088,1089,1090,1091,1092]): print(k,i,s)
        if k=='C25' and re.search('FEATURES_WOMD_HISTORY|k31_a|writeheader|ALL_NAMES|donor_indices|fold_of|csv.writer|csv.DictWriter',s):print(k,i,s)
print('No additional path from receipt dereferenced. No real field or manifest accessed.')
