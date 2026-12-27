"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"1554":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit.sh","1d7501bbdf8a6174caf4fab98becd8ce9fe6d6472d8eb1d0289b10674665fa10"],"1555":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract.json","071010cd7b3d97d00609d508e7bd5c7616f4d10e1bb11ec5ac4ea4dacbdacca8"],"1558":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive.py","53c521d031193d04ef8ea1c8ffd0bed2a17b3c39627a80c1841259f905c323ca"],"1559":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\assemble_visit.txt","11621bc8911b708d88f33a1b44f7e160eb851ebbf63a979d320d899d4d0240fd"],"1560":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\mock_visit.py","b76a1e8bf323dba627907df5f32a169f16816907e05f0bdf39f66be61882416c"],"1561":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_visit.py","c4a68f297a476e5734dd188180796d56e76b279e0f0c0a4c51f7ff63f5f8510a"],"1562":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_donor.py","0a99822c53a0a1efdad09e96f34a67907214f36f43aeed4592f3cf758c6de541"],"1563":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_donor.txt","a6cec969702792882795341a116f48fe5769860d6254aadeee87720243c8c9eb"],"1564":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\PLAN_VISIT_27.md","80249ba40e33c0d28bd8d1f8a561e52a1dc0210e0d854aa3ad78cf3a409098ed"],"1565":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_PLAN_VISIT_27.txt","4823b373d4c578132ade820eff09327bd521dfe14fd026b5dd692165ff634aee"],"1566":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_visit.txt","5c37cab3b90da04836f3fc3edf761d8db213d2508314e1117c8046c1fb361a17"],"1567":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\paper_PLAN_VISIT_27.txt","4e66960a667916e303e7e18281160da22b534ba1e9d56649320ad893b1f121e2"],"1580":["cl_mainline_coord_resume_20261226\\takeover\\records\\sc27_projection_receipt.py","780788a13e7665a478105ca419355b88519fac46969e70e881b3a2831ebbbde4"]}
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
src={}
for k,(f,h) in pins.items():
    v=Path(f).read_bytes()
    check(k,sha(v),h)
    src[int(k)]=v.decode('utf-8-sig')
def chk_claims(n,N):
    ls=src[n+1].strip().splitlines()
    check('receipt:'+str(n),ls[1].split()[-1],pins[str(n)][1])
    check('result:'+str(n),ls[-2:],['flags: 0','RESULT: PASS'])
    lines=[r.split(' | ') for r in src[n].splitlines() if r.startswith('C') and (' | sha | ' in r or ' | exec | ' in r)]
    check('refs:'+str(n),len(lines),N)
    for k,kind,path,val in lines:
        if not(path.startswith('T5\\') and '..' not in Path(path[3:]).parts):raise ValueError(k)
        check(k,sha(Path(path[3:]).read_bytes()),val)
chk_claims(1564,50)
for code in (1558,1560,1561,1580):
    ast.parse(src[code])
    check('parse '+str(code),True,True)
rows=src[1566].strip().splitlines()
check('candidate rc',rows[-1],'RESULT: PASS')
for when,tag in [('before','script'),('after','after')]:
    key=pins['1561'][1]
    check('harness '+when,rows.count(f'{tag} observed {key} expected {key}'),1)
    for k,i in [('1641',1554),('1642',1555),('1643',1558),('1644',1560),('PLAN_VISIT_27.md',1564),('CLAIMS_PLAN_VISIT_27.txt',1565)]:
        h=pins[str(i)][1]
        check(f'{when} {k}',rows.count(f'{when} {k} observed {h} expected {h}'),1)
groups=['positive','zero','tie','small','nine','front','ambiguous','operand','swapped','control','w2','mask','H','donor','ssh']
for mark in ('BEGIN ','END '):
    check(mark,[s[len(mark):] for s in rows if s.startswith(mark)],groups)
for name,rc in zip(groups,[0]*5+[83]*2+[81]*5+[82]*2+[87]):
    sub=rows[rows.index('BEGIN '+name):rows.index('END '+name)]
    def value(label):
        hits=[line[len(label)+10:].split(' expected ')[0] for line in sub if line.startswith(label+' observed ')]
        if len(hits)!=1:raise ValueError((name,label,len(hits)))
        return ast.literal_eval(hits[0])
    check(name+' exits',value('process and port'),(1,rc,rc,rc,int(rc!=0)))
    first=rc in (0,82,87)
    check(name+' receipt states',value('files'),(first,first,rc==0,rc==0,rc!=0))
    check(name+' sealed opens',value('sealed opens'),0 if rc==83 else 9)
    check(name+' opens',value('all opens'),9 if name=='front' else 15 if name=='ambiguous' else 25 if rc==81 else 26)
    if first:check(name+' W2 and control',value('W2 and control'),(12,True))
    bad={'operand':'source-CG','swapped':'closed','control':'same-route-W2','w2':'W2-bits','mask':'stage-error','H':'H-identity','donor':'stage-error'}
    if name in bad:
        check(name+' reason',value('stage reason and no value'),(73,sha(bad[name].encode()),None))
    if name=='positive':
        check('early projection',value('independent block observed'),True)
        for mask,n in [('all',16),('own',15)]:
            check('coverage '+mask,value('coverage '+mask),10)
            check('borrowed '+mask,value('donor hand point '+mask),238./n)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
