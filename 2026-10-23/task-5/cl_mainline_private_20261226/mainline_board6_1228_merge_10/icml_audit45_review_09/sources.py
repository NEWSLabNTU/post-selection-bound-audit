from pathlib import Path
from hashlib import sha256
import sys
refs=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md","66ace6ee7889ae70313824b01a0886d7913ce893c63ed02a06f94ec553149fcd"],["cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES_3.txt","421109e778a4460f71fb15c7fb415b4b41115f2a1ba6e2e5e3ffe6fd0fba2b92"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"],["cl_mainline_owner_20261225\\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt","f5cce37e85981fbfcf80930237f75fc745fad27a2dfb118f1523a66144ee4efa"],["cl_mainline_owner_20261227\\OWNER_REOPEN_SELECTOR_0017_20261229.txt","7e53b55c3c9e480c5056d5b5525796576ad341bf936c91d979950dd1151bdb69"],["cl_mainline_owner_20261227\\OWNER_COMMON_ERROR_CONTROL_0143_20261229.txt","e11f47618ae5b27795fbba6d6692b0db69e1a55e85fec5bb2e9ba8afa8729207"],["cl_mainline_ledger_overflow_20261225\\LEDGER_ENTRY_20261225_2126.md","b25d2368d93cba83d3cb149f285b9cd0ad0916eee6746c9941eb1cc728a71836"],["cl_mainline_private_20261226\\cl_dg_1227\\supp04_r4_sim_20261229.py","4d8cce658b4d5db4a4eba56de104453c451d43626cac0180aa3793aaa915d8fd"],["cl_mainline_private_20261226\\cl_dg_1227\\supp04_r4_check_20261229.txt","7a8650830ea62cdbb5a057787f53d4138f6cacdead8728beaa1ecea5dcdcfb84"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_08\\paths.py","5f4e8bb169a6a41c66cc1c24a116b78762dce7b96a9c0ef14ff05ae57838d068"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_08\\records\\paths.txt","701b5832f8fd5800752dcbf9ae67e4ea285c7755af560f8a984ba7845984a941"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_08\\pilot.py","2c2017411baff5244648f6823da4eb35c883fc69dba6930e1cfac2242565884c"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_08\\records\\pilot.txt","b502e379c48f01626f82d654bc434bb3faae1bdeb22df8de6454490b37641c47"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_08\\R4_CENTER_REVIEW_r2.md","4645e88828e730602d98e2213c518cfab9f57a9180b2bdd70f6a6cedc71c3af8"]]
print(sys.version)
for i,j in [(0,1),(13,None)]:
    p,h=refs[i]
    r=Path(refs[j][0]) if j is not None else Path(p).with_name('CLAIMS_'+Path(p).stem+'.txt')
    txt=r.read_text(encoding='utf-8-sig').splitlines()
    print('Receipt',r,'expected RESULT: PASS and',h,'observed',txt[-1],[x for x in txt if x.startswith('draft sha256 after fill:')])
    assert txt[-1]=='RESULT: PASS' and 'draft sha256 after fill: '+h in txt
for p,h in refs:
    q=Path(p);obs=sha256(q.read_bytes()).hexdigest()
    print(q.name,'expected',h,'observed',obs)
    assert obs==h
print('Receipt and source checks:',len(refs),'of',len(refs))
for i in [3,4,5,6]:
    lines=Path(refs[i][0]).read_text(encoding='utf-8-sig').splitlines()
    print('context',i,*(l[:220] for l in lines[:4]))