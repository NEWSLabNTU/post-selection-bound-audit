"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"1584":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"1585":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"1586":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py","7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4"],"1587":["cl_mainline_coord_resume_20261226\\takeover\\records\\sc27_projection_receipt_rt.py","dbc06b7c2695c818bb0a10b549530676ed85d05b490228378489aab1bdc0f5b7"],"1671":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12747_10.4.42.241\\meta.json","010935b9161c6c5324293017218b2324996a354426d9b95de620ad7c09dd07a1"],"1680":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_SC_AFTER_TIMEOUT_20261227.json","8b5d18f38942cb53dae2b7aad53e5327a91b6c4adea2451754179aef2fc0eda9"],"1681":["cl_mainline_coord_resume_20261226\\takeover\\RECOVERY_MTR_SCG_12747_PC_20261227.md","228f9cef35bec4649197fe8ff7b4d5ac569fff1fcafb50b2bef30ae56ae90007"],"1682":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECOVERY_MTR_SCG_12747_PC_20261227.txt","fd4c2b31c52e58def41d3ff1423b1f5ae02fdd64ebf1d1ab112c70f627741e93"],"1686":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py","3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5"],"1687":["cl_mainline_coord_resume_20261226\\takeover\\records\\sc27_pc_resume_receipt.py","6146d4fc63d634bc49e38f281554767773f932b402e3ba33be9f30b2b7aaabaf"]}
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

a='mtr_womd_sc_visit_1227'
b='mtr_womd_sc_resume_1227'
for orig,new in [(1586,1686),(1587,1687)]:
    check('target count '+str(orig),src[orig].count(a),1)
    check('target count '+str(new),src[new].count(b),1)
    rx=src[orig].replace(a,b)
    if orig==1587:
        check('receiver hash count',rx.count(pins['1586'][1]),1)
        rx=rx.replace(pins['1586'][1],pins['1686'][1])
    check('only declared changes '+str(new),rx==src[new],True)
    check('on-disk bytes '+str(new),sha(rx.encode('utf-8')),pins[str(new)][1])
    check('old leaf absent '+str(new),src[new].count(a),0)
    check('compiled '+str(new),compile(rx,'resume','exec',dont_inherit=True) is not None,True)
check('dispatch',pins['1681'][1] in src[1682] and src[1682].strip().endswith('RESULT: PASS'),True)
check('pinned request',json.loads(src[1585])['request'],pins['1584'][1])
check('identical request',json.loads(src[1671])['request_sha256'],pins['1584'][1])
check('same contract',pins['1585'][1] in src[1686] and pins['1585'][1] in src[1687],True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
