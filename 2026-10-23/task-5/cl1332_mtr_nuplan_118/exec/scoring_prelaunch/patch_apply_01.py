p = 'DRAFT_APPLY.md'
s = open(p, encoding='utf-8').read()
for a, b in (
    ("|Wayformer 计划第 327 行 [C01]，MTR 计划照它移植|", "|Wayformer 计划第 327 行 [C01]。MTR 计划第二版照它移植，负责人 12 月 3 日已签 [C26]|"),
    ("|四套账拷到 241 本机盘，逐片核摘要|我|241 登录；约 183 GB 空间，没查过够不够 [N03]|按 118 今天的读速约 2.7 小时 [N03]|",
     "|账本拷到 241 本机盘，逐片核摘要|我|241 登录；一颗约 92 GB，两颗 183 GB，空间没查过 [N03]|按 118 今天的读速，一颗约 1.3 小时 [N03]|"),
    ("|装批处置件（06、07 各一份）|负责人签|第 20 号凭据的查因结果|—|", "|装批处置件，06、07 各一份|负责人签|两颗的查因都已全过 [C20]，等一句“收进来比较”|—|"),
):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
p = 'build_scoring.py'
s = open(p, encoding='utf-8').read()
a = "    for cid, kind, path, *rest in RES['CLAIMS_APPLY']:"
assert s.count(a) == 1
s = s.replace(a, "    c.line('C26', T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/SIGNATURE_A_NUPLAN.md', 'The owner signs nuPlan §8.6 and its dependencies')\n" + a)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
