"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"1584":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"1585":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"1586":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py","7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4"],"1671":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12747_10.4.42.241\\meta.json","010935b9161c6c5324293017218b2324996a354426d9b95de620ad7c09dd07a1"],"1680":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_SC_AFTER_TIMEOUT_20261227.json","8b5d18f38942cb53dae2b7aad53e5327a91b6c4adea2451754179aef2fc0eda9"]}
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

# Derive the only admissible new local receiver solely in memory. No program import, no connection.
a=b'mtr_womd_sc_visit_1227'
b=b'mtr_womd_sc_resume_1227'
v=Path(pins['1586'][0]).read_bytes()
check('source identity',sha(v),pins['1586'][1])
check('prior leaf occurrences',v.count(a),1)
check('new leaf occurrences before',v.count(b),0)
check('assignment',v.count(b"pc.TARGET=pc.PRIVATE/'"+a+b"'"),1)
w=v.replace(a,b)
check('inverse',sha(w.replace(b,a)),pins['1586'][1])
print('prospective receiver from single substitution',sha(w))
check('identical station contract',json.loads(src[1585])['request'],pins['1584'][1])
check('original call',json.loads(src[1671])['request_sha256'],pins['1584'][1])
check("after",own(),sys.argv[1])
