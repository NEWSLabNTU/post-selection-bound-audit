from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
C=Path('cl_mainline_coord_resume_20261226/takeover')
S=Path('cl_mainline_second_use_20261226')
T=Path('cl_mainline_threeway_20261226')
A=Path('cl_mainline_private_20261226/dg_review_1227_a1')
print(datetime.now().astimezone().isoformat(),sys.version,sys.argv)
def compare(name,actual,expected):
    print(name,actual,'expected',expected,flush=True)
    if actual!=expected: raise RuntimeError(name)
for parent,stem,expected in [
    (C,'REVIEW_SPEED_SEGMENTS_20261227',None),
    (C,'RECEIPT_SPEED_JOIN_ROUTE_20261227',None),
    (C,'QUEUE_FALLBACK_SUPP02_20261226',None),
    (C,'RECEIPT_FALLBACK_SAME_WINDOWS_20261226',None),
    (C,'HANDOFF_DONOR_AND_MTR07_START_20261226',None),
    (T,'NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2','cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf'),
    (S,'MECHANISM_AUDIT_DEEPENING_D_AND_G_20261227','a573d4e6cb272e1b732be09bd9fecb303ab7ba806b7e8d70d26bf582d921dd7d'),
    (S,'DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5','437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e'),
    (S,'DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r7_MERGED_FINAL','f1304e9730b733fd2f348b4e41981b3b370d28d4b88dec9fac3e9433558a4cec'),
    (A,'DIRECTION_AND_MENU_REVIEW_20261227','ca2a5fbe2963b10297b2f7c6d296eb0a3fd53bba3e68badd20c62f63545d12d4')]:
    doc=parent/(stem+'.md')
    check=parent/('CLAIMS_'+stem+'.txt')
    compare(str(check),check.is_file(),True)
    receipt=check.read_text(encoding='utf-8-sig').strip().splitlines()
    compare('last',receipt[-1],'RESULT: PASS')
    line=next(x for x in receipt[:4] if 'sha256 after fill:' in x)
    key=line.split('sha256 after fill:')[-1].strip()
    if expected: compare('receipt',key,expected)
    compare(str(doc),sha256(doc.read_bytes()).hexdigest(),key)
owner=Path('cl_mainline_owner_20261226/OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt')
compare(str(owner),sha256(owner.read_bytes()).hexdigest(),'c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc')
print('RESULT: PASS')