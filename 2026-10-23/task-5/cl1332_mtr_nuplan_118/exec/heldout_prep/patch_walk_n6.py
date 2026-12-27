from pathlib import Path
p = Path('DRAFT_WALK_HELDOUT_r2.md')
s = p.read_text(encoding='utf-8')
def sub(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
sub("[C80]。改了四处：", "[C80]。改了五处：")
sub("- 写进了主线总表（二）对第八节四问的答复 [C85]。\n", "- 写进了主线总表（二）对第八节四问的答复 [C85]。\n- **加答一问：** N6 起点上的逐替换增益，能做 [C94]。见第四节末尾。\n")
sub("各臂的加权和六条最小两个指标、供体重选还没有 [N06]。", "各臂的加权和六条最小两个指标、供体重选还没有 [N06]；N6 起点那一项有了试验版 [C95]。")
sub("|三颗的账本随时可读，标签还在内存|" if "|三颗的账本随时可读，标签还在内存|" in s else "|S 的出手标志与所选键|已存 [C26]|不改|0|\n",
    "|N6 起点上的逐替换增益（新加）[C94]|试验版写好了 [C95]|封存之后、清内存之前加一段|每套账约 {N6_MIN} 分钟，见节末|\n|S 的出手标志与所选键|已存 [C26]|不改|0|\n")
sub("- 以上各项都标“补充分析，非登记终点”。\n", """- **补项不重读账本。** 首选轨迹在开标签之前、核对账本那一遍就存进内存，补项从那里取。六套账共 7.2 GB 内存，不落盘 [C96]。
- 以上各项都标“补充分析，非登记终点”。

**新加的一项：N6 起点上的逐替换增益** [C94]

能做。试验版接在接标签第 2 版后面，已在开发集上用造的标签跑过整套 [C95][C97]。

|问|答|
|---|---|
|怎么算|起点取 N6 冻结的实际输出：出手的窗是校准输出减去 N6 的步，不出手的窗就是校准输出。每个合法替换一个数：起点误差，减去“起点加上（替换后首选减原生首选）”的误差 [C95]|
|两个汇总|每窗最好的一个，不低于零；S 选中的那个，带符号，S 不出手记零。照登记的窗、录制、车日三层等权，逐颗和三颗平均都报，两种带都算 [C98]|
|多用多少时间|留出规模推算：每套账约 {N6_MIN} 分钟，六套约 {N6_MIN6} 分钟，按 4 个进程 [C99][N03]|
|多用多少空间|硬盘 239 MB（六套）[C96]；内存 7.2 GB，就是上面那份首选轨迹，和别的补项共用 [C96]|
|不出手的窗，是不是逐个等于校准起点那一组|是，逐位相同：{N6_ZERO} [C100]|
|该失败的例子|把位移取成相对校准输出的差，{N6_WRONG} 个窗全部查出 [C101]|
|它坏了会不会连累主件|不会。造了两种故障：中途报错、进程死掉。两次都只记缺，登记文件逐字节不变 [C102][C103]|

口径页里有三处要写明 [N04]：

1. **没有合法替换的窗记零，留在分母里。** 校准菜单计划 v1 就是这样定的 [C104]；来件没有写这一句。
2. **运算次序用 V − (P − 起点)。** 这和现存校准起点那一列一致 [C29]，“逐个相等”才能做到逐位相等。换成 C + (V − P)，只能在舍入以内相等 [N03]。
3. **两种装批都算。** 证书那套也从正式账冻结的 N6 输出出发，原生首选也取正式账的，与现存校准起点那一列同一做法 [N05]。

试验版只为答这一问。正式的第 3 版等口径页定稿，和其他补项一起写 [N07]。
""")
sub("把供体重选、各臂另两个指标、严格数值界一次加齐 [N07]", "把供体重选、各臂另两个指标、严格数值界、N6 起点这一项一次加齐 [N07]")
p.write_text(s, encoding='utf-8')
b = Path('build_walk_heldout_r2.py')
t = b.read_text(encoding='utf-8')
a = "2: '没有登录 241，没有进、没有列、没有数留出目录；数字取自已有回执、118 的运行记录和本机计时'"
assert t.count(a) == 1
t = t.replace(a, "2: '没有进、没有列、没有数留出目录；241 上只碰开发集的文件和造的标签；数字取自已有回执、118 与 241 的运行记录和本机计时'")
a = "import json  # noqa: E402\n"
assert t.count(a) == 1
t = t.replace(a, '''N6D, N6L = X / 'heldout_n6', X / 'total_1225/records/n6.log'
c.line('C94', T5 / 'cl_mainline_round_20261225_night/NOTE_TO_COORDINATOR_NUPLAN_THIRD_ORIGIN_20261225.md', '**留什么**：每个可替换窗、每个合法替换，一个标量')
c.sha('C95', N6D / 'supplement_n6.py', %r)
c.out('C96', N6D / 'CHECK_PC_03.txt', r'^FACT gains 40 MB per ledger, 239 MB for six; Top-1 kept in memory 1\\.19 GB per ledger, 7\\.2 GB for six$')
c.out('C97', N6L, r'^RESULT PASS$')
c.out('C98', N6D / 'CHECK_PC_03.txt', r'^PASS N9 weights and both bands equal the registered analysis on N6 minus C-med ')
c.out('C99', N6L, r'^ *[0-9]+ FACT item seconds, 4 workers: ')
c.out('C100', N6L, r'^ *[0-9]+ PASS S6 without an N6 step the group is the calibrated-start group, bit for bit ')
c.out('C101', N6L, r'^ *[0-9]+ PASS S6 must fail: displacement from the calibrated output ')
c.out('C102', N6L, r'^ *[0-9]+ PASS S9 fault: recorded as missing, the join ends, registered files unchanged ')
c.out('C103', N6L, r'^ *[0-9]+ PASS S9 dead_worker: recorded as missing, the join ends, registered files unchanged ')
c.line('C104', OPS / 'PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md', '合法空菜单只有不动，$H_C=0$')
import json  # noqa: E402
''' % __import__('hashlib').sha256(Path('../heldout_n6/supplement_n6.py').read_bytes()).hexdigest()[:8])
b.write_text(t, encoding='utf-8')
print('patched')
