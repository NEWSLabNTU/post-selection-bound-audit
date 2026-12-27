from pathlib import Path
from hashlib import sha256
import sys,json
print('Python',sys.version,'stdlib only')
files=json.loads(r'''[["cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227.md","1fc648936793075863d942373b8b787b73132c29adf77d195dac03417ec750a6"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r6_MERGED_FINAL.md","7f35a79d8884a232ca1487323528b6bec21e67bab3f2084e5cdc51f3de1664a3"],["cl_mainline_private_20261226/cl_mtr_womd_1227/READING_MTR_WOMD_MAIN_AND_CODEX_REVIEW_20261227.md","7e5b2799d9b439439a65051784fecbbb15d2ca70be4f047c31d8e2f2cffb0bf1"],["cl_mainline_private_20261226/mtr_womd_main_held_1227/handoff02/MTR_F_MAIN_PRIVATE.tsv","c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b"],["cl_mainline_private_20261226/mtr_womd_main_held_1227/handoff02/HELD.tsv","3f4ae5e817c2dfd6dce35459b530479a037af5843ca507335256ab65aa657aeb"],["cl_mainline_private_20261226/mtr_womd_main_held_1227/handoff02/proof.json","f60f115cb83bd4f6c0374fe104759a3d288b03ff2ddc6f61de1908e8dac06c2f"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/main_held_pc_1227/records/receipt_restore241.txt",null],["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_private_20261226/speed_response_20261227/SPEED_POLICY_REVIEW_20261227.md","250d582a9e43a3b77b90b86ace4cd1caced4107562e1b504e005982e8f01b293"],["cl_mainline_mtr_sign_20261226/SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md","ae781e4ff3cb3ff966dcbb47d651f50db5c6be8050880b649727e60eb73f8ffd"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_owner_20261226/OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt","c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc"]]''')
def check(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(2)
def dig(p):return sha256(p.read_bytes()).hexdigest()
for k in ['research-core','research-analysis']:
    print(k,dig(Path('C:/Users/12254/.codex/skills',k,'SKILL.md')))
for n,(p,h) in enumerate(files,1):
    p=Path(p)
    if n in [1,2,3,8,9,10,11]:
        hits=[]
        for a in p.parent.glob('CLAIMS_'+p.stem+'*.txt'):
            s=a.read_text('utf-8-sig').splitlines()
            if s and s[-1]=='RESULT: PASS' and any('draft sha256 after fill: '+h in v for v in s):
                hits.append([a.name,h,s[-1]])
        print('receipt',n,hits)
        check(str(n)+' matching pass',bool(hits),True)
    if h:check(str(n)+' '+p.name,dig(p),h)
    else:print('receipt admin sha',dig(p))
record=Path(files[6][0]).read_text('utf-8-sig').splitlines()
check('receipt checked status',record[-1],'RESULT: PASS')
for p,h in files[3:6]:
    check('receipt bound '+Path(p).name,any(Path(p).name in l and h in l for l in record),True)
print('RESULT: PASS')