"""Sixth edit of my own scoring drafts (not delivered), after reading the assembled text."""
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
    ('- 和 Wayformer 用过的打分入口比，差别只在种子、检查点和账本的绑定 [N05]。',
     '- 程序从 Wayformer 07 用过的打分包改来，改了读 64 条候选、保留六条的地方，逐处差异全文在 `DIFF_vs_wayformer_s07.diff` [C62]。打开标签那一段只换了登记摘要、种子和日志标题 [N05]。'),
    ('前五行是登记点名、每颗打分前要做的。', '前五行是登记点名、每颗都要做的。'),
    ('没有失败文件，正式回执通过 [C14]|', '没有失败文件，正式回执通过 [C14][C63][C64]|'),
    ('|部署两个包，核评估名单。索引摘要今天已写进去 [C12][C36]|', '|部署两个包，核评估名单。索引摘要今天已写进去 [C12][C36]；第七节第 2 条批了，就换成候选包 [N02]|'),
    ('其余还在跑 [N03]。两份正式账还等 08 的放行件 [N02]。', '其余还在跑 [N03]。今天我给 06、07 做的查因和它共用 GPU1，其中一项等显存从 16:38 等到 16:55 [N05]，所以 08 这次核对会超过 1.8 小时 [N03]。两份正式账还等 08 的放行件 [N02]。'),
])
edit('DRAFT_WALK.md', [
    ('**结论：现在不能放行。** 第一次开标签之后，还有三行没演练过（第 7、9、11 行）[N05]。',
     '**结论：现在不能放行。** 第一次开标签之后，还有三行没演练过 [N05]：\n\n- 第 11 行（全量正式账）：靠第 5 行的全量演练补上 [N02]。\n- 第 9 行（对账）：开标签之前先把两边日志对一次 [N02]。\n- 第 7 行（打开真实标签文件）：不碰标签就演练不了。这一段代码和 Wayformer 07 真实开过两次的那段相同，只换了登记摘要、种子和日志标题 [C33][C34][C35]。'),
])
edit('build_scoring.py', [
    ("    c.out('C61', R /", "    c.sha('C62', B.parent / 'DIFF_vs_wayformer_s07.diff')\n    c.out('C63', WF / 'RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt', r'^CHECK no_failure_files PASS$')\n    c.out('C64', WF / 'RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt', r'^CHECK formal_receipt_passed_primary_equals_backup PASS$')\n    c.out('C61', R /"),
    ("    for cid, kind, path, *rest in RES['CLAIMS_WALK']:", "    c.sha('C33', B.parent / 'DIFF_vs_wayformer_s07.diff')\n    c.out('C34', WF / 'RECONCILE_REAL_F3_S07_OUTPUT_01.txt', r'^CHECK access_h5_digest PASS$')\n    c.out('C35', WF / 'RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt', r'^CHECK access_opened_usable PASS$')\n    for cid, kind, path, *rest in RES['CLAIMS_WALK']:"),
])
edit('make_results_text.py', [
    ("'**对打分的首选轨迹影响多大。** 每个动作取四种次序里最差的一次，看首选轨迹的平均位移：',",
     "'**对打分的首选轨迹影响多大。** 每个动作取四种次序里最差的一次，看原来那条首选轨迹自己平均动了多少。首选换成另一条的 %d 次和 %d 次 [C40][C41]，不在这个数里：' % (b10['06']['top1_changes'], b10['07']['top1_changes']),"),
])
