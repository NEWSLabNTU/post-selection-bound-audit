# -*- coding: utf-8 -*-
from pathlib import Path
from hashlib import sha256
import sys
t=Path(__file__).resolve().parents[2]
def digest(p):
    return sha256(p.read_bytes()).hexdigest()
for i,(name,h) in enumerate([
 [
  "cl_mainline_private_20261226\\debt_r8_review_1227_01\\REVIEW_DEBT_AND_MTR_20261227_r2.md",
  ""
 ],
 [
  "cl_mainline_private_20261226\\debt_r9_review_1227_01\\REVIEW_CHAIN_AND_FLOOR_20261227.md",
  ""
 ],
 [
  "cl_mainline_private_20261226\\loss_split_20261226\\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md",
  ""
 ],
 [
  "cl_mainline_private_20261226\\mtr_sci_review_1227_01\\MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.md",
  ""
 ],
 [
  "cl_mainline_private_20261226\\student_limit_group_1228_01\\STUDENT_LIMITS_20261228.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_K407_118_20261228_r2.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_118_DEV08_REPORT_ONLY_20261228.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\HANDOFF_118_K407_AND_DEV08_20261228.md",
  ""
 ],
 [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md",
  ""
 ],
 [
  "cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md",
  "c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"
 ],
 [
  "cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md",
  "bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"
 ],
 [
  "cl_mainline_private_20261226\\menu_signal_20261226\\TRANSFER_AND_SIGNAL_20261226_r2.md",
  ""
 ],
 [
  "cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_DEBT_20261227.md",
  ""
 ],
 [
  "cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_BOTH_ENDS_20261227.md",
  ""
 ],
 [
  "cl_mainline_private_20261226\\r16_sign_review_1228_01\\REVIEW_SIGNING_PAGE_20261228.md",
  ""
 ],
 [
  "cl_mainline_private_20261226\\debt_r10_review_1227_01\\REVIEW_BOTH_ENDS_AND_GATES_20261227.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_CARD27_BYTE27_20261227.md",
  ""
 ],
 [
  "cl_mainline_threeway_20261226\\DECISION_LOCAL_ACL_20261226.md",
  ""
 ]
],18):
    p=t/name
    print(i,p.name)
    if not p.is_file():
        print('No text in index')
        continue
    v=digest(p)
    if h:
        print(i,'bound digest observed',v,'expected',h)
        assert h==v
    else:
        print(i,'local text',v)
    for q in sorted(p.parent.glob('CLAIMS_'+p.stem+'*.txt')):
        extra=q.stem[len('CLAIMS_'+p.stem):]
        if extra and not extra[1:].isdigit():continue
        r=q.read_text(encoding='utf-8-sig').splitlines()
        print('receipt',q.name,'last',r[-1],'target',r[1])
        if r[-1]=='RESULT: PASS' and v in r[1]:
            print('DOC',i,v,digest(q),q.name)
print('Inventory complete, use only current accepted texts.')