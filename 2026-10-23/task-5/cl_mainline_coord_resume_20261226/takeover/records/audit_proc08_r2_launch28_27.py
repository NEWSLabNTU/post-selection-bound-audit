# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"3083":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_08_B01_P01_28.json","50b8d2bf94bd5314688fbff9758a6117454bb7475ee8b726add5dd2504846412"],"3086":["cl_mainline_coord_resume_20261226\\takeover\\PREP_APPROVED_08_DIAGNOSTIC_20261228.md","74a1992d392d89beb27233d2e367ab4c5f4d812b6fb9669e0a36dabd0137b97b"],"3087":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_APPROVED_08_DIAGNOSTIC_20261228.txt","50a338989fdc187cf0a2fd47a7ba816bafa916c550205a096cef31abdcb1836f"],"3164":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228\\REQ_D01.sh","7682ac18b161099c4db37c0db6b0f192f57d3559031219b80efc1aec183bbb6c"],"3165":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228\\REQ_G01.sh","2f9894d1bcea52bf00ca82c18e79f435fa1300f4fb37a31b1ee3a7f6ca5affa7"],"3180":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_D01_G01_PARALLEL_20261228_r3.md","bcb66fdc917bcb298362ba9b10553614c3dd6a77d6d6d5602ceb56271856d4af"],"3181":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_D01_G01_PARALLEL_20261228_r3.txt","3fe6dc14d91c89ca2da05dea3039a0bb8caf2edd3eea2ad95c40a4d38ce40730"],"3196":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_D01.txt","fa1335e06d9412205a04beabea3a03bcf94a31ae4c253700144f31931913f484"],"3197":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_G01.txt","8b6d5e1d429ab468fb2c8fd718a8112548c5ef79c4d8652d67453ae4ca37394d"],"3198":["cl_mainline_coord_resume_20261226\\takeover\\NEW_ENV_BINDING_AND_SCAN_28_20261228.md","d1bd51e75ce30de224eee445ecf25a967c430f6616ecfb8d9d04ad5097be0667"],"3199":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_NEW_ENV_BINDING_AND_SCAN_28_20261228.txt","aa98289aed5cbe03825ed79a3d0dd0f4965081cabead42b0f4d20c5eb1b07fc4"],"3221":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_D01.sh","54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec"],"3222":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_G01.sh","dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086"],"3223":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\bindings_r2.diff","088d120403e711baaabb3842553a54b89f99b0e1fb560de304862d67a69a6113"],"3224":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\PLAN_REBIND28_v2.txt","3c728ec7ac93f0cc93da2df83feb145a44c3c16cbf9d9802c13e2bb8d060c0ab"],"3225":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\full_entry_r2.py","97c00dae0e845d6124dc0e22aacabee31defa7e97384aaf357702e5e095ff793"],"3226":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\records\\full_entry_r2.txt","10e8575d2a470a679542a0e412d8dd8ccd60f7f4681b717a516a895854763d8b"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)

for i in [3086,3180,3198]:rc(i)
for old,new in [(3164,3221),(3165,3222)]:
    check('lines',[i for i,(a,b) in enumerate(zip(lines(old),lines(new)),1) if a!=b],[8,24,141])
    expected=buf[old].replace(b'importlib import metadata\n',b'importlib import metadata as package_metadata\n').replace(b'{k:metadata.version(k)',b'{k:package_metadata.version(k)').replace(b"CASE='DEV08_CAUSE28'",b"CASE='DEV08_CAUSE28_R2'")
    check('exact',sha(buf[new]),sha(expected))
    check('scientific bundle',sha(buf[new].split(b'\nBUNDLE=')[1]),sha(buf[old].split(b'\nBUNDLE=')[1]))
check('observed',lines(3226)[-1].startswith('PC_ONLY, two full outer simulations and two version faults.'),True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
