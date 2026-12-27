# 验收计划：NDPNet T1 入口 r5 与原端 r5（科研（11），2026-12-23）

依据：SUPP01_NDP_T1_RUNTIME_20261223.md（b26f3df4…）第二节第 1、3 条与第三节；SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md（ed9732bc…）第一节；业主 20:50 第 1、4 条。本计划在第一次运行下列检查之前写成，摘要另记在会话记录里。只用本机自造数据；不碰真值、标签、封存件。

被检对象（首跑前摘要）：
- entry35/win35.py b400a7d51a23ca9b94b06b5f7efb0d1962d2e2a758c47e3b9778649d13673356
- entry35/entry35.py 3c9bb7a2a511ee4e0931fc2e03024625081d38f72c05fb95fd16082d593deb84
- host241/t1_prog35.py 099a2e220148ca5b5621d342f69a6b69e890df2265e16fdf1d420febec62a894
- host241/t1_run.py（r5）493ca3cfa426050eea5756e7c33317dcc7e446dc2a88c5e1b159a2898e64eb58

检查脚本：
- walk_t1_r10q.py fd5e7504d9a41a8a72f81200ab3e36b4fa9da496570a496c25f4a1f6e368f94c
- compare_r10q_01.py ae89915e1db127afd53de94c765d353e8f8b9ba233ba4e7e20be5a81bc22de1a
- test_win35_01.py 8e23e5108ee159fa8638367db1c2af65ea5db5ed16c9703375b0c1ab91bc27a2

| 行 | 性质 | 保护的约束 | 检查与期望值（来源） | 必须通过的情形 | 必须不通过的单项违例 |
|---|---|---|---|---|---|
| W1 | 加了逐窗模块和进度模块后，正式产物除 actions.jsonl 多出四个字段、seed.json 的 rows 摘要随之变化以外，逐字节不变 | SUPP01 第三节“其余输出逐字节不变” | compare_r10q_01.py，对照 r4/out_r8q_good01（同一批自造数据、同一入口链 r4 的输出） | r10q 正常走查的输出 | 某行去掉四字段后重新编码与 r8q 不等（脚本逐行比，任一行不等即 FAIL）；任一普通文件字节不同即 FAIL |
| W2 | 四个字段只在主先验视图（F0-29）出现；有替换菜单的窗为数，无菜单的窗为 None；出错时全为 None | SUPP01 第三节“只用主先验视图”“出错记缺失” | compare_r10q_01.py，mode values / missing | 正常走查 values；winfault 走查 missing | 任一行缺字段、F0-36-weight6 出现字段、无菜单窗有值，即 FAIL |
| W3 | 三颗都写成（模块的自查全部通过：选择一致、作用标记复现、修正量复现、行值复现） | 同一次读、同一组折内拟合 | test_win35_01.py 读结果 json 的 win_log | 三颗均为 written | 任一颗不是 written 即 FAIL |
| W4 | 数值就是定义所说的量：带符号投影、该折阈值、两次所选拟合的预测残差逐帧长度均值（毫米） | SUPP01 第三节三个量的定义 | test_win35_01.py：W4a 复现、W4b 独立重算（逐元素相乘求和；逐帧 sqrt(x²+y²) 的均值 ×1000） | 自造数据第一颗 | W4c 翻一个已作用窗的投影符号，必须被模块拦下；W4d 把一折阈值改成某已作用窗的绝对投影，必须被拦下；W4e 把 S 所选拟合的一帧挪 0.01 米，独立重算必须不等；W4f 把一个已作用窗的方向取反，独立重算必须不等 |
| W5 | 模块出错不影响主表、旗标和终点聚合 | SUPP01 第三节“出错不能中断” | walk_t1_r10q.py winfault（extract 直接抛错）＋ compare_r10q_01.py missing | winfault 走查到底、RESULT PASS，比对 PASS | 若走查因模块出错而中断，或主产物有任何其他字节不同，即 FAIL |
| W6 | 四个字段不进联合文件、导出摘要、终点聚合 | SUPP01 第三节“不进联合文件和导出” | compare_r10q_01.py W6 段 | 只有 actions.jsonl 含字段名 | 其他任一文件含字段名即 FAIL |
| W7 | 进度模块只加记录行，不改结果；装上后能还原 | SUPP01 第二节第 3 条“进度行” | W1 本身（走查装了 t1_prog35，含 3 步计时）；结果 json 的 restored 四项为真；progress.jsonl 含 seed start、fit stage、policy fit、seed written、timing | 正常走查 | 若计时或进度行改动任一主产物，W1 即 FAIL |

本机不能检的部分（只能在 241 上检）：t1_run r5 的 8 核钉住、策略训练 8 线程、会话字段新规则、/proc 峰值重置、200 步计时。它们在 241 的两份短步数整链和干跑里检；整链的预期结果只记实测，不预设数值。

未列出但要防的（我的工具，不阻断）：两份整链同时跑时内存不够就改成一份接一份（启动脚本按可用内存判定）。
