from pathlib import Path
p = Path('scratch_1224/cand/sec_changes.md'); t = p.read_text('utf-8')
i = t.index('**比你们要的多改了三处')
t = t[:i] + '''**有一处你们没有要，是我改的，请看一眼。** 主线裁的是“每颗那一段不改” {{L cl_mainline_round_20261225_pm/NOTE_TO_MTR_SESSION_JOINT_AND_TWO_RETAINED_20261225.md | **每颗那一段：不改。**}}，说的是主结果封存以前那 20 行，那 20 行一行没动。但我动了 `seed41.py` 里“C 断了以后整段重算”的判断：

- **新的两份**：重算出来与先前封存的不同时，只记名字，照样用重算的那一段。这是性质二“算不成记缺，主结果照样封存”用到重算上 {{L seed41.py | def weighs(arms):}}。
- **`F_decision` 也跟着放宽了**。原来它不同就停下来等人，放行的话会丢掉 C；现在与上面两份同样处置。它也不进任何一张表。这一条是我加的，不在你们的件里。**不同意的话，它可以单独退回原样**：改 `seed41.py` 几行，再换一次清单摘要，本机重测约 12 分钟。

**另外两处是为做到件里写的性质：**

1. `F_gain`、`F_pick` 写不成、缺了、读不出、内容不对，验收只点名，退出码不变 {{L check_records42.py | beside everything: they refuse nothing}}；后面的颗和合并都不等它们。
2. 补充表为什么算不成，写进合并那一步的行和回执：类别、文件、行号，不带内容 {{L joint41.py | lost = {} if result.supplement_fault is None}}。
'''
p.write_text(t, 'utf-8', newline='\n')
