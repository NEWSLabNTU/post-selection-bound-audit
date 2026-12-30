"""Preserve all terms and the r2 proof; bind the renamed reader without a digest cycle."""
from intake_b import here,t5,eq,checked,receipt
from anchor_b import fresh
from pathlib import Path
from difflib import unified_diff
import sys

items={
9: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\intake_b.py","7439084ec04ea9ba8ff0c6ba89b6268ec2b555a3789702e513f2c6bf4db549ec"],
56: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\doc_b.py","b4784d393adca07c1ecdee1a1e1b3f359446f93234a98b9f7cb339ffe1a2f376"],
57: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\identity_b.py","66e748e548d726d3bd194eaaad6e273580375c60ac0969ba8cb309c05745c9e7"],
65: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\PLAN_ORIGIN_29B_r2.md","e0adbdc868ca0f9f793124a8850f1ffba5d5880ab3a3d3968f79b2b09f163b56"],
68: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\CLAIMS_PLAN_ORIGIN_29B_r2.txt","bdf58b35693734f772c668f84fbf68b7a6e90420317c978d73f61be66868ec1d"],
69: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\gate_plan_b_r2.txt","90926c6d99d14b5e8138bccd341c594e2679676c275d94868d259c7a6499c90b"],
70: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\reason_b.txt","ffeb91093a018e8a296710054ee05c27c74703b912854d4fab0356a73d1b8bcf"],
71: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\anchor_b.py","5241a99f94cf8cfe9ce60af0f8c9cecf94d09e43973a598ff38640478ad7ba50"],
72: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\confirm_b.py","cf3ccddf428b53281da383b9d23f92dac5e198b066dae78be53bb191f0c37cc0"],
73: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\reader_b.diff","524aa8e9ed40bfa693e6b6ba333f0295e7217b70f117c794f6d79bbff3e2efd7"],
74: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\admin_29b\\records\\anchor_b.txt","1c4248c4604025e70f05752dedfdc9d19f88287f69a3b3cfbcb8c29ee8201471"],
}

if __name__=='__main__':
    me=sys.argv[1]
    checked(Path(__file__),me)
    documents={i:checked(t5/p,h) for i,(p,h) in items.items()}
    receipt(documents[68],items[65][1])
    src=documents[65]
    lines=src.decode('utf-8').splitlines(True)
    alt=lines[:]
    base=items[57][1]
    nxt=items[72][1]
    for n in [15,16,17,74]:
        row=lines[n-1]
        eq(f'L{n} previous name and pin',(row.count('identity_b.py'),row.count(base)),(1,1))
        alt[n-1]=row.replace('identity_b.py','confirm_b.py').replace(base,nxt)
    eq('reader references',[n for n,(x,y) in enumerate(zip(lines,alt),1) if x!=y],[15,16,17,74])
    eq('only name and pin',''.join(alt).replace('confirm_b.py','identity_b.py').replace(nxt,base).encode('utf-8')==src,True)
    eq('end',lines[-1].strip(),'```')
    eol='\r\n' if lines[8].endswith('\r\n') else '\n'
    appendix=r"""C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\PLAN_ORIGIN_29B_r2.md | e0adbdc868ca0f9f793124a8850f1ffba5d5880ab3a3d3968f79b2b09f163b56
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\CLAIMS_PLAN_ORIGIN_29B_r2.txt | bdf58b35693734f772c668f84fbf68b7a6e90420317c978d73f61be66868ec1d
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\gate_plan_b_r2.txt | 90926c6d99d14b5e8138bccd341c594e2679676c275d94868d259c7a6499c90b
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\reason_b.txt | ffeb91093a018e8a296710054ee05c27c74703b912854d4fab0356a73d1b8bcf
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\anchor_b.py | 5241a99f94cf8cfe9ce60af0f8c9cecf94d09e43973a598ff38640478ad7ba50
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\reader_b.diff | 524aa8e9ed40bfa693e6b6ba333f0295e7217b70f117c794f6d79bbff3e2efd7
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admin_29b\records\anchor_b.txt | 1c4248c4604025e70f05752dedfdc9d19f88287f69a3b3cfbcb8c29ee8201471"""
    alt[-1:-1]=[t+eol for t in appendix.splitlines()]
    alt[23:23]=[
        '本配套版取代 r2 的首跑脚本绑定。第十五至十七行和 C57 只换同一脚本的文件名与摘要，r2 及其回执仍是程序读取的底本。新脚本只改原第一百六十八、一百六十九行的两处文件名，理由和精确差异随附 [C57][C65][C68][C69][C70][C71][C73][C74]。'+eol,
        '本配套版须先由原门核符。仅执行这一次本机核对，不重试首拒或运行旧程序，原三项比较与反例保持原文 [C03][C56][C57][C65][C68][C73][C74]。'+eol]
    delta=''.join(unified_diff(lines,alt,fromfile='PLAN_ORIGIN_29B_r2.md',tofile='PLAN_BOUND_29B.md',n=1))
    fresh(here/'records'/'binding_b.diff',delta.encode('utf-8'))
    fresh(here/'PLAN_BOUND_29B.md',''.join(alt).encode('utf-8'))
    checked(Path(__file__),me)
    print('PRE-RUN PLAN PREPARED. Gate required separately.')
