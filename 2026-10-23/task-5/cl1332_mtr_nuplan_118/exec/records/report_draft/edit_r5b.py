"""REPORT_DRAFT_r4.md -> r5 and build_report_r2.py -> r3 (only the draft name): premise rows, who added the detail run, direction of the change, the one open decision."""
from pathlib import Path


def edit(src, dst, pairs):
    s = Path(src).read_text(encoding='utf-8')
    for a, b in pairs:
        if s.count(a) != 1:
            raise SystemExit('%d times: %r' % (s.count(a), a[:60]))
        s = s.replace(a, b)
    with open(dst, 'x', encoding='utf-8', newline='\n') as f:
        f.write(s)


edit('REPORT_DRAFT_r4.md', 'REPORT_DRAFT_r5.md', [
    ('写于 {{NOW}}。', '写于 {{NOW}}。取代同一天生成、没有交付过的第一版 `REPORT_MTR_NUPLAN07_LEDGERS_118_20261224.md`。'),
    ('原来的首选轨迹自己动了 @ODD_MOVE@ mm，概率从 @ODD_P@ [C84]', '从正式账到证书账，原来的首选轨迹自己动了 @ODD_MOVE@ mm，概率从 @ODD_P@ [C84]'),
    ('现在可以拿这两份账去申请评分。评分不在本次授权内 [C03]。', '现在可以拿这两份账去申请评分。评分不在本次授权内 [C03]。\n\n**请负责人定一件事：** 07 那个真的换了首选的动作，要不要单独做双精度查因。我建议不查，在评分申请里写明就行：它是 256 万个动作里的 1 个，放大的机制已在核对组里查明 [N06]。要查的话，得在 GPU1 上另跑一次，也要新的放行 [N06]。'),
    ('明细程序是 [C86]，只发过一次 [C87]。', '换首选的明细是我自己加的，没有人要求；程序是 [C86]，只读两颗已有的账，只用 CPU，发过一次 [C87]。'),
    ('|`@CERT_RECORD@` [C41]|结论 1|\n', '|`@CERT_RECORD@` [C41][C80][C81]|结论 1、4|\n|`s07_s06_detail_top1_01.txt` [C83][C85]|结论 5|\n'),
])
edit('build_report_r2.py', 'build_report_r3.py', [("REPORT_DRAFT_r4.md'\n", "REPORT_DRAFT_r5.md'\n"), ('"""r2 of build_report.py: adds the Top-1 detail record.  Fill REPORT_DRAFT_r4.md from', '"""r3 of build_report.py: adds the Top-1 detail record.  Fill REPORT_DRAFT_r5.md from')])
