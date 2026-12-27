"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"1513":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"1554":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit.sh","1d7501bbdf8a6174caf4fab98becd8ce9fe6d6472d8eb1d0289b10674665fa10"],"1555":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract.json","071010cd7b3d97d00609d508e7bd5c7616f4d10e1bb11ec5ac4ea4dacbdacca8"],"1558":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive.py","53c521d031193d04ef8ea1c8ffd0bed2a17b3c39627a80c1841259f905c323ca"],"1580":["cl_mainline_coord_resume_20261226\\takeover\\records\\sc27_projection_receipt.py","780788a13e7665a478105ca419355b88519fac46969e70e881b3a2831ebbbde4"],"1584":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"1585":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"1586":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py","7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4"],"1587":["cl_mainline_coord_resume_20261226\\takeover\\records\\sc27_projection_receipt_rt.py","dbc06b7c2695c818bb0a10b549530676ed85d05b490228378489aab1bdc0f5b7"],"1589":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_build.py","620c4d8cadc3e750323d40245d27ef577f7e8c3b0ae00567c33784af6a55a179"],"1590":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_build.txt","843e0c3ec762ac53244dd0c0a94046d59566d20690f7b441ca02097811b6642f"],"1591":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_delta.diff","e575fac37e5a40fabb2dc68e193fe89c647530b637b42c88b1cfde26add4f4a1"],"1594":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\resource27.py","a7c122b5ea46ef9d3c60cadb0d36d33d08bfb18fa3e86c1386ec49f9e978f9ea"]}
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
before,after=json.loads(src[1555]),json.loads(src[1585])
expected=json.loads(src[1513])['interpreter']['sha256']
check('hash guard',src[1594].splitlines()[1],"EXPECTED_EXECUTABLE="+repr(expected))
old="""if __name__=='__main__':
    try:status=station()
"""
slot=src[1594]+old.replace('=station()','=resource_entry()')
check('single preamble',src[1584].count(slot),1)
check('outer shell and old body',sha(src[1584].replace(slot,old).replace(after['contract'],before['contract']).encode()),pins['1554'][1])
check('rebound contract',after,dict(before,contract=sha(json.dumps([before['contract'],sha(slot.encode())],separators=(',',':')).encode()),request=pins['1584'][1]))
code=src[1584].split("<<'SC_VISIT_27'\n")[1].rsplit('\nSC_VISIT_27',1)[0]
modules=[ast.literal_eval(i.value) for i in ast.parse(code).body if isinstance(i,ast.Assign) and getattr(i.targets[0],'id',None)=='PROGRAMS']
check('bound stages',len(modules),1)
check('both stage bytes',{k:sha(v.encode()) for k,v in modules[0].items()},before['programs'])
def update(blob):
    return blob.replace('contract.json','contract_resource.json').replace(pins['1555'][1],pins['1585'][1])
check('receiver only rebound',sha(update(src[1558]).replace('one_visit.sh','one_visit_resource.sh').encode()),pins['1586'][1])
ast.parse(src[1587])
check('coordinator receipt only rebound',sha(update(src[1580]).replace(pins['1558'][1],pins['1586'][1]).encode()),pins['1587'][1])
check('after',own(),sys.argv[1])
print('RESULT: PASS')
