"""Fifth edit of my own scoring drafts (not delivered): the cause is found, so the order row, the disposition and the open items get their final form."""
from pathlib import Path
H = Path(__file__).resolve().parent


def edit(name, pairs):
    p = H / name
    s = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:60])
        s = s.replace(a, b)
    p.write_bytes(s.encode('utf-8'))


edit('DRAFT_APPLY.md', [
    ('{B10_TEXT}\n\n**地图并列的清点还没做。** 第二版计划要 MTR 自己数一次 [C35]。它影响解释，我读作不挡打分 [N04]。',
     '### 打乱次序为什么超线\n\n{B10_TEXT}\n\n**地图并列的清点还没做全。** 第二版计划要 MTR 自己数一次 [C35]。{TIE_SCAN}它影响解释，我读作不挡打分 [N04]。'),
    ('|{B10_TODO}|统筹、负责人|一句裁定|—|', '|打乱次序超线的处置|负责人定，文件我来备|见第七节第 2 条 [N02]|—|'),
    ('|全量合成标签演练，量内存和用时|我|241 登录|约 3 小时 [N03]|', '|全量合成标签演练，量内存和用时；加上打乱次序处置件的该过和该拒两种情形|我|241 登录|约 3 小时 [N03]|'),
    ('2. {B10_ASK}', '2. {B10_ASK}'),
])
edit('DRAFT_EVIDENCE.md', [
    ('|输入核对（T1、T2、T4）|', '|07 的原位写回对照，计划第 130 行 [C23]|100 窗全部替换的结果|`writeback_mtr.py`|不读标签，以后也能补|只登记，入口不查|排在 08 的核对后面，自己跑，还没结果 [N03]|\n|输入核对（T1、T2、T4）|'),
])
