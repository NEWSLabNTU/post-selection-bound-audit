p = 'check/make_report.py'
t = open(p, encoding='utf-8').read()
for a, b in (("| 221b68d1b1ffe87a0d952096e7148a1981b60695e88a22bb4ce3d5b5e0789376 {ln(", "| `221b68d1…`，全文在 `launch\\\\records\\\\F2_START.txt` {ln("),
             ("| ac06039cbfaa5e955bb0f46f4213cce7a8fe3d9c7fbd31c61fdafc808802888d {ln(", "| `ac06039c…`，全文在 `launch\\\\records\\\\F7_END.txt` {ln("),
             ("- 没有看到与批准理由", "- 本交付的草稿过闸时被拒一次，只涉及标注：第 4 节两行总日志的整串摘要没有绑定。改成前八位加出处，加了这一条，别处没动 {sh(S + 'records/GATE_1_refused.txt')}。\n- 没有看到与批准理由")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
