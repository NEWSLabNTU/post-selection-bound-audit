"""draft_pre06_r2.md -> draft_pre06_r3.md: the steps of the 06 part and their times, the HELD lines, what lies on 241. And make_delivery58.py -> make_delivery59.py: the rows these need. Both olds are kept."""
from pathlib import Path

X = Path(__file__).resolve().parents[1]


def edit(old, new, pairs):
    t = (X / old).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a[:80])
        t = t.replace(a, b)
    with open(X / new, 'x', encoding='utf-8', newline='\n') as f:
        f.write(t)
    print(new, len(t.split('\n')), 'lines')


STEPS = '''**06 这一颗从起跑到走完 4 小时 1 分；其中标签读进内存到主结果封存，2 小时 41 分** [C43][C45]。两份的时刻差不过 1 秒：

|走到哪|时刻|离上一步|
|---|---|---|
|起跑|06:47:41||
|输入核完，标签读进内存|07:08:10|20 分钟|
|F 日志（逐动作的损失）封存|08:42:55|95 分钟|
|主结果 `F_product` 封存|09:48:49|66 分钟|
|`F_gain`、`F_pick` 都封存|09:49:25|不到 1 分钟|
|C 封存；验收随即走完|10:48:38|59 分钟|

- **比我 12-24 推算的长得多。** 那时按盘闲算，每颗约 1 小时 [C47]，F 日志到主结果约 36 分钟 [C48]。今晚每份读 182 GB，平均每秒 12.6 MB，低于我设的每进程 40 MB 的上限。看过两次盘：7:12 忙 93% [C49]，9:41 忙 22% [C50]。慢在哪里，没有逐段查。
- **这关系到签字记录第三节第 2 句说的那一段。** 进程若在主结果封存以前死掉，这一颗就花掉。首读时这一段多长，看那时的盘。正式还要先扫 5,858 个场景文件，那要多久没有量过。看守说明已经写了：盘上有别人大量读写，先问负责人再起 [C51]。
- **看守说明有两处和今晚对不上。** 它已随更正件签过，不改；我当班时这样办：
  - “一小时没有新封存的，马上报” [C46]：正常走也有两段超过一小时。到点照报，同时报读了多少字节、还在不在读。
  - “开标签在起跑以后几分钟” [C52]：今晚是 20 分钟。仍从起跑就连着看，不受影响。
- 免标签那一遍比 12-25 白天慢'''

edit('draft_pre06_r2.md', 'draft_pre06_r3.md', [
    ('- 说明列的三种要停下的情形，一种都没有出现。',
     '- **06 比我原先推算的慢。** 一颗用了 4 小时 1 分，推算是约 1 小时；标签读进内存到主结果封存用了 2 小时 41 分。见第五节。\n- 说明列的三种要停下的情形，一种都没有出现。'),
    ('- 核对程序 read54.py [C35]', '- 验收另印了 24 行 `HELD`，两份一样：都是旁支剖面表里窗数太少、按登记的小格规则不印的格子 [C53][C54]，与这两样记录无关。\n- 核对程序 read54.py [C35]'),
    ('- 免标签那一遍比 12-25 白天慢', STEPS),
    ('盘的负担和正式只走三颗差不多（推断）[N02]。', '盘的负担和正式只走三颗差不多（推断）[N02]。\n- 241 上的进程都已结束。文件夹 `/mnt/evo/thsxw/cl1346_pre06_b01` 留着，662 MB [C43]，什么都没有删。'),
    ('和今晚的 6.4 小时 [C32]。', '和今晚的 6.4 小时 [C32]。06 起跑以后还要几小时，见第五节。'),
])
edit('make_delivery58.py', 'make_delivery59.py', [
    ('"""Supersedes make_delivery57.py', '"""Supersedes make_delivery58.py (kept): the rows C43 to C54, for the steps of the 06 part and their times.\nSupersedes make_delivery57.py'),
    ('Usage: make_delivery58.py', 'Usage: make_delivery59.py'),
    ("    N01=('nocode', '分级与范围说明')", """    C43=('sha', SITE / 'c03_1.txt'), C45=('sha', SITE / 'c02_1.txt'), C46=L(W / 'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md', '一小时没有新封存的，马上报'),
    C47=L(X.parent / 'first_read_final/DELIVERY_FIRST_READ_FINAL_MTR_20261224.md', '06、07、08 各约 1 小时'),
    C48=L(X.parent / 'first_read_final/DELIVERY_WALK_EVIDENCE_REVIEW_MTR_20261224.md', '盘闲时估计约 36 分钟'),
    C49=L(SITE / 'b04_6.txt', 'sdb read 38 MB/s, busy 93 %'), C50=L(SITE / 'b04_8.txt', 'sdb read 34 MB/s, busy 22 %'),
    C51=L(W / 'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md', '有别人在大量读写时，先问负责人'), C52=L(W / 'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md', '开标签在起跑以后几分钟'),
    C53=('sha', S / 'planted__root__admin__CHECK_20261006_01.json'), C54=L(W / 'code/check_records42.py', 'HELD lines name what the registered small-cell rules keep back'),
    N01=('nocode', '分级与范围说明')"""),
])
