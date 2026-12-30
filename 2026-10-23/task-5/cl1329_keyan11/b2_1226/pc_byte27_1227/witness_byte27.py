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

for i in (19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52):
    s=lines[i-1]
    if re.search('dense|trace.cuts|restricted|mtr|sealed|holdout|private|look_item4b.*done|truth|groundtruth|labels|annotation',s,re.I):continue
    print('C06',i,s)
src=checked('C19')
for i,j,k in ((110,111,28),(112,113,19)):
    path=src[i-1].split("'")[1]
    digest=src[j-1].split("'")[1]
    print('C19',i,'path in old receipt row',k,'observed',path in lines[k-1],'expected for full match',True)
    print('C19',j,'digest in old receipt row',k+1,'observed',digest in lines[k],'expected for full match',True)
for k,n in [('main','main.py'),('history','fixed_history_pc.py'),('slots','r9_input.py')]:
    path=pins['C13098'][0].parent/n
    b=path.read_bytes()
    print(k,path.relative_to(T),hashlib.sha256(b).hexdigest())
    for i,s in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if re.search('dense|trace.cuts|restricted|mtr|sealed|holdout|private',s,re.I): continue
        if re.search(r'json\.loads|features_sha|feature[s]?\b|k31_a|set\(x\)|def |history\.|\.write|\.dump|X_FIELDS|KEYS',s,re.I):
            print(k,i,s[:320])
print('No deployment, log, config or target opened from this administrative receipt.')
