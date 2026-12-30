"""Read only the governing design, its receipts, and the named synthetic example."""
from pathlib import Path
import hashlib
import re
pairs=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt","8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c"],["cl_supp04_paired_futures_20261229\\next_n\\step_p\\HANDOFF_SKEW_29P.md","1ac06b33e60caa6924a665c96e3a5924c06528bee03ba213f6e13ed506c1a2b8","cl_supp04_paired_futures_20261229\\next_n\\step_p\\CLAIMS_HANDOFF_SKEW_29P.txt","e545a819ff87ace5a50a67c58bc90b582b26166f4bfea96a6cdba551419642de"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md","35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES_3.txt","741197ef000c82d973465190a104a09b3f5efbc13e6736aae7231a732192f214"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2","cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\CLAIMS_MAINLINE_BOARD_6_20261228_r7_4.txt","2fe84b4d132b1536650c1300d40a9a2407667c4806018c93fb4de40e951a5e40"]]
def check(name,b,a):
    print(name,'observed',b,'expected',a)
    if b!=a: raise SystemExit(1)
def sha(x):return hashlib.sha256(Path(x).read_bytes()).hexdigest()
for f,h,r,t in pairs:
    check('receipt '+r,sha(r),t)
    receipt=Path(r).read_text(encoding='utf-8-sig')
    check('last',receipt.rstrip().splitlines()[-1],'RESULT: PASS')
    check('bind',h in receipt,True)
    check('document '+f,sha(f),h)
base=Path(pairs[0][0]).read_text(encoding='utf-8-sig')
for number,l in enumerate(base.splitlines(),1):
    if number < 210 and re.search(r'重抽|分母|分位|区间|配对带|带宽|2000|2,000|逐窗|集中',l):
        print(number,l[:320])
pins=Path(r'cl_supp04_paired_futures_20261229\records\fit.tsv')
check('fit sources',sha(pins),'6b996a7f022fd3481c5f6b9a192783a285b1a1b73d4520a7a6b17952f9c68f63')
common=Path(r'cl1329_keyan11\da29\r2\collect_01\fit29\common.py')
check('level rule',sha(common),dict(l.split() for l in pins.read_text(encoding='utf-8-sig').splitlines())['common.py'])
for n,l in enumerate(common.read_text(encoding='utf-8-sig').splitlines(),1):
    if 'LEVEL' in l or 'P95' in l: print(n,l[:245])
print('No actual predictions, labels or real results requested.')