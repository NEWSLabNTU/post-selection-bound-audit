# -*- coding: utf-8 -*-
"""template.md and make_delivery.py after the speeds of 243 came: two arm scripts to choose from (02: one process on card 0, two on card 1; 03: one on each), the hours of both, the new tests."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]


def change(name, pairs):
    p = H / name; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
    for x, y in pairs: assert a.count(x) == 1, (name, a.count(x), x[:80]); a = a.replace(x, y)
    p.write_bytes(a.encode('utf-8')); print('done', name)


change('template.md', (
    ('1. **按摘要批准起跑脚本** `scripts\\arm118_ndp07_@@NN@@.sh` [C10]：\n\n   `@@ARMSHA@@` [C10]\n\n   批了我就挂上，它自己等零幅 N2 正常结束 [C51]。\n',
     '1. **两个起跑脚本里批一个，按摘要。** 两个只差每张卡几个进程 [C10][C17]。\n\n   | 脚本 | 卡 0 | 卡 1 | 要多久 |\n   |---|---|---|---|\n   | **`scripts\\arm118_ndp07_02.sh`，我建议这个** | 1 个 | 2 个 | @@MIXED@@ 小时 [C46] |\n   | `scripts\\arm118_ndp07_03.sh` | 1 个 | 1 个 | @@EQUAL@@ 小时 [C41] |\n\n   `@@ARMSHA@@`（02）[C10]\n\n   `@@ARMSHA3@@`（03）[C17]\n\n   批了我就挂上，它自己等零幅 N2 正常结束 [C51]。理由在第 2 节后面。\n'),
    ('| 怎么跑 | 每张卡 @@PROCS@@ 个进程，是 243 量出来的数 [C40] |\n| 要多久 | @@HOURS@@ [C41] |\n', '| 怎么跑 | 每张卡几个进程写在一个小文件里，两张卡可以不同 [C50] |\n'),
    ('\n## 3. 每片核对什么\n', '''
**为什么建议 02。** 你定的是“用 243 测出来的数” [C01]，照字面是 1 个，也就是 03：243 上 2 个进程的速度是 1 个的 0.84 倍，3 个是 0.91 倍 [C40]。但三档量的时候，243 的卡上都有别人的作业，而且换过；118 的卡现在只有我们 [N01]。空卡上 2 个进程是快是慢，那组数看不出来 [N02]。

- 02 让两张卡同时用正式片量，做完几片就知道哪种快，不另外占卡 [N02]。
- 量错的代价小：2 个进程若和 243 上一样慢，这一臂最多多 @@MORE@@ 小时 [C46][N02]。
- 量对的好处大：118 后面还有 07 的零幅 N2、08 的两条零幅臂和两颗的 0.1 m 子集，每卡 1 个进程约 @@LATER@@ 小时；若 2 个进程能像 DenseTNT 那样快到 1.5 倍，约 @@LATERGAIN@@ 小时 [C47]。

两头的时间差在折算口径：按每秒 34.7 次前向，或按每窗抽取次数加权 [C48]。都是估计；零幅 N2 或正幅中途要卡，就往后顺延 [N02]。

## 3. 每片核对什么
'''),
    ('- **作业的替身测试：42 条全过** [C25][C26]。包括零幅 N2 没正常结束就不起、正幅在做时不起新片、让卡、续跑、盘和内存不足。\n', '- **作业的替身测试：@@CASES@@ 条全过** [C25][C26]。包括零幅 N2 没正常结束就不起、正幅在做时不起新片、让卡、续跑、盘和内存不足。两张卡进程数不同的三种写法各按写的数起 [C28]；没写或写错的六种、程序被改过的一种，都不起 [C29]。\n'),
    ('- **四个脚本在 118 上整套走了一遍，只用处理器，没有碰卡** [C30]：\n', '- **02 那一套四个脚本在 118 上整套走了一遍，只用处理器，没有碰卡** [C30]：\n'),
    ('演练换掉的地方都列在文件里 [C67]。', '03 没有单独演练：再起、让卡、进度三个脚本和 02 逐字节相同，起跑脚本只差进程数和包的文件名 [C66][C68]。演练换掉的地方都列在文件里 [C67]。'),
    ('| 验收计划；首次运行前记下的摘要 | [C65][C66] |', '| 验收计划；首次运行前记下的摘要（02、03） | [C65][C66][C68] |'),
))
change('make_delivery.py', (
    ("F + r'outputs\\test_ndp_job_01.txt'", "F + r'outputs\\test_ndp_job_02.txt'"),
    ("out('C26', W, r'^PASS ', 42)", "out('C26', W, r'^PASS ', X['cases']), out('C28', W, r'^PASS 10b_[12]_on_card_0_and_[123]_on_card_1 ', 3), out('C29', W, r'^PASS 11_\\w+_starts_nothing . observed \\(25, \\[\\]\\) ', 7), sha('C17', F + r'scripts\\arm118_ndp07_03.sh')"),
    ("out('C40', NT, r'^PROCESSES chosen %d ' % X['procs']), out('C41', NT, r'^HOURS '),", "out('C40', NT, r'^SPEED243 one 1\\.1364 two 0\\.9543 three 1\\.038 two_over_one 0\\.840 three_over_one 0\\.913 chosen 1$'), out('C41', NT, r'^HOURS one_and_one '), out('C46', NT, r'^HOURS one_and_two '), out('C47', NT, r'^LATER on 118 after this arm '), out('C48', NT, r'^ONE_PROCESS_118 hours '),"),
    ("('@@PROCS@@', str(X['procs'])), ('@@HOURS@@', X['text']),", "('@@ARMSHA3@@', digest(F + r'scripts\\arm118_ndp07_03.sh')), ('@@EQUAL@@', ' 到 '.join(X['equal'])), ('@@MIXED@@', ' 到 '.join(X['mixed'])), ('@@MORE@@', X['more']), ('@@LATER@@', X['later']), ('@@LATERGAIN@@', X['later_gain']), ('@@CASES@@', str(X['cases'])),"),
    ("('C66', f'PLAN_DIGESTS_ARM_{nn}.txt'),", "('C66', f'PLAN_DIGESTS_ARM_{nn}.txt'), ('C68', 'PLAN_DIGESTS_ARM_03.txt'),"),
    ("('@@NN@@', nn), ", ''),
    ("X = json.loads((H / 'outputs/NUMBERS_TIME_NDP_01.json').read_text());", "X = json.loads((H / 'outputs/NUMBERS_TIME_NDP_01.json').read_text()); X['cases'] = len(re.findall(r'^PASS ', P(W).read_text(encoding='utf-8'), re.M));"),
))
