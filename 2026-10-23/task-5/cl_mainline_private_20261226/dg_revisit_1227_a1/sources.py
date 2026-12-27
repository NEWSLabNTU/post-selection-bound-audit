from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
print(datetime.now().astimezone().isoformat(),sys.version,sys.argv)
def check(k,x,y):
    print(k,x,'expected',y,flush=True)
    if x!=y: raise RuntimeError(k)
D=[None]+["cl_mainline_coord_resume_20261226/takeover/REVIEW_SPEED_SEGMENTS_20261227.md","cl_mainline_coord_resume_20261226/takeover/RECEIPT_SPEED_JOIN_ROUTE_20261227.md","cl_mainline_coord_resume_20261226/takeover/QUEUE_FALLBACK_SUPP02_20261226.md","cl_mainline_coord_resume_20261226/takeover/RECEIPT_FALLBACK_SAME_WINDOWS_20261226.md","cl_mainline_coord_resume_20261226/takeover/HANDOFF_DONOR_AND_MTR07_START_20261226.md","cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md","cl_mainline_second_use_20261226/MECHANISM_AUDIT_DEEPENING_D_AND_G_20261227.md","cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r7_MERGED_FINAL.md","cl_mainline_private_20261226/dg_review_1227_a1/DIRECTION_AND_MENU_REVIEW_20261227.md","cl_mainline_owner_20261226/OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt","cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_SPEED_CUSTODIAN_20261227.md","cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r8_MERGED_FINAL.md","cl_mainline_private_20261226/cl_dg_1227/JUDGEMENT_CODEX_DIRECTION_AND_MENU_20261227.md","cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md","cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_PRELOOK_SEVEN_REPRESENTATIVES_20261227.md","cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","cl_mainline_consult_deepen_20261225/LEDGER_SNAPSHOT_20261225.txt","cl1329_keyan11/b2_1226/deliv/B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md","cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","cl1329_keyan11/b2_1226/null_core.py","cl1329_keyan11/b2_1226/b2_item4_03.py","cl1329_keyan11/da29/r2/collect_01/fit29/cl298_core.py","cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md","cl1329_keyan11/b2_1226/deliv/B2_NULL_PERSEED_TABLE_20261226.md","cl1329_keyan11/b2_1226/b2_null_run_01.py","cl989_keyan3_dispatch_womd_open_readings/exec/PROJECTION_SIGN_FIELDS_20261211.json"]
review=Path(D[10]).read_text(encoding='utf-8-sig').splitlines()
pins={l.split(' | ')[0]:l.split(' | ')[-1] for l in review if ' | sha | ' in l}
for i,j in {7:'C01',8:'C07',9:'C03',10:'self',11:'C08',17:'C06',18:'C09',19:'C19',20:'b2',21:'C22',22:None,23:None,24:'C21',25:'C24',26:'C23',27:'C20'}.items():
    p=Path(D[i])
    h={'self':'ca2a5fbe2963b10297b2f7c6d296eb0a3fd53bba3e68badd20c62f63545d12d4','b2':'c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9'}.get(j,pins.get(j))
    if i in {17,19,20,24}:
        c=p.with_name('CLAIMS_'+p.stem+{17:'_3',20:'_2'}.get(i,'')+'.txt')
        check(str(c),c.is_file(),True)
        lines=c.read_text(encoding='utf-8-sig').strip().splitlines()
        check('claims',lines[-1],'RESULT: PASS')
        check('binding',next(x for x in lines[:4] if 'sha256 after fill:' in x).split('sha256 after fill:')[-1].strip(),h)
    if h: check(str(p),sha256(p.read_bytes()).hexdigest(),h)
    else: print('Source only, no external hash supplied',str(p),sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')