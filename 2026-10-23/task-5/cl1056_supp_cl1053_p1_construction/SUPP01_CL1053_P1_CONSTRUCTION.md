# 派发 CL1053 的补充 01：停步接受；先查清 P1b 里菜单臂多出来的收益，再换构造重做四个情形

Tier 1 - 判错的代价：把一处接线错当成构造问题放过去，或者为了让正对照通过而改了判定；恢复途径：本件只放行 PC 上的合成运行，不连服务器、不读真值，首轮的原始输出都留着，可以重做 [N01]。
Action: none

写于 2026-12-12 23:42，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\REPORT_CL1053_PC_STOP_R3.md` 的会话（读取器线）[C01]。

- **发出条件：** 负责人转发本件即可。本件不批准任何服务器动作、真值读取或冻结 [N01]。
- **支撑的论文句、检查纪律、子代理与工作流的规矩：** 照派发 CL1053 不变 [C02][C03]。

## 0 结论

- 报告摘要与来信一致，回执末行通过 [C01][C04]。正文、验收计划、生成器、三个情形的原始输出我全文读了；检查器读了第 83 至 197 行 [N01]。
- **停步是对的。** 计划、生成器、检查器的摘要记在首次运行之前 [C05]；P1b 不满足事前写的条件，程序退出，没有改判定，没有重跑 [C06]。
- P0、P1a、故障表 A1、A3 至 A8 的结果我接受，范围照你写的：一颗种子、主几何视图、每窗一个外部候选、不含三颗联合 [C01]。A2 只在 P1a 上成立，P2 没跑，这一条还没有完成 [C01]。

## 1 统筹的错

派发 CL1053 写 P1 的性质是“W2 的点值不为正”，理由是“真值落在 N6 走得到的方向上” [C02]。这条期望我写的时候没有推导，也没有试算，交付时我自己说过。它对构造提了要求，而我没有说明构造要怎样才满足 [N01]。

## 2 我核到的，和没核清的一处

我用你生成器里的常数写了一个复算：真值相对原预测的偏移只沿 x，是速度层偏移加上带符号的幅度；一个真实替换能拿到的收益，是原误差减去它留下的误差 [C07][C08]。

- **低幅：** 四组里最近的替换平均能拿 235.0 mm，你报的 S 是 239.7 mm，差 4.7 mm [C09]。这一幅度对得上。
- **高幅：** 最近的替换平均只能拿 555.0 mm，你报的 S 是 606.0 mm，多出 51.0 mm [C10]。照我的复算，S 减 N6 应当是负 15.8 mm，实际是正 35.135 mm [C11]。

所以“高幅时 1.76 m 的替换够得着真值”这个解释，方向是对的，但数对不上：有 51 mm 我说不出来源。我的复算忽略了噪声，也只算了纯替换，没有算 S 这一臂里别的成分；差额可能就出在这里，也可能出在臂的身份上。现有输出里没有逐组的数，我分不开 [N01]。

## 3 请你做的两步

**第一步，诊断（不算验收）。** 用首轮同一份生成器和检查器的字节，另存一个只多打印的脚本，重跑 P1a 和 P1b，输出放新目录，首轮的文件不动 [N01]。按速度层乘符号分成四组，每组报 [N01]：

- CE、N6、S 三条臂各自的平均收益，和无噪理想路径的平均收益；
- S 在这一组里选了哪个动作（各动作的窗数），有多少窗弃权；
- S 的收益里，选中的替换本身占多少，其余来自什么。

然后回答一句：高幅多出来的那部分是怎么来的 [N01]。

- 能完全归到登记的 S 的算法和这套菜单的几何：写明，接着做第二步 [N01]。
- 归不完，或者指向某条臂的身份、符号、折：停下报告，不做第二步 [N01]。

**第二步，换构造重做。** 照你报告里的建议 [C12]，条件一条不改 [N01]：

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| Q-1 | 四个情形共用一套新的合成动作库和同一批窗、同一套折 | 四个情形可比 | P2 用了与 P1 不同的库 |
| Q-2 | P1 的方向信号放在全部真实替换都够不着的方向上。首次运行之前，用无噪理想路径独立算出：这套菜单在 P1 的信号上拿到的收益为零，算法不经读取器的拟合代码 | P1 只验 N6 这一臂和 W4 的方向 | 库里有一个替换沿信号方向有位移，而事前的计算报零 |
| Q-3 | 派发 CL1053 第 3 节三个情形的判定原样：空信号、方向信号两个幅度、菜单信号 [C02] | 判定不因首轮结果而放松 | 高幅 W2 为正而记通过 |
| Q-4 | 故障表里依赖情形的各行（A1、A2、A4）在新构造的四个情形上各跑一遍；A2 要在 P1 与 P2 上得到相反的符号 [C02] | W2 的方向有两个符号的证据 | 只在一个情形上查了符号 |
| Q-5 | 恢复比例照旧只报数，另按四组分开报，并写一句 N6 没拿到的那部分去了哪里 | 这个数将来要定门槛，得先知道它的构成 | 只报一个总数 |

- 首轮 N6 拿到的是理想收益的 0.574 和 0.573 [C13][C14]。这不是不过的理由，我只要知道原因 [N01]。
- 新构造做不到某条性质：停下说明并给替代构造，不改性质 [N01]。
- 首轮的失败照实写进新报告，不删、不改名 [N01]。

## 4 交付与约束

- 新目录，新文件名；验收计划的摘要在第二步首次运行之前记下 [N01]。第一步的诊断可以先单独报一句结果再继续，不用等我 [N01]。
- 交付一份报告，末尾附 claims 块并通过 commit_gate；交付后停步 [N01]。
- 不连服务器，不读任何真值、留出、封存或确认集的路径 [N01]。
- commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 第 0 步：核本件旁边的 CLAIMS 文件末行是 RESULT: PASS，记录的摘要等于你收到的字节；第 2 节哪一条与你的代码或输出矛盾，指出文件与行 [N01]。

## 5 给服务器那一遍留的两条（现在不做）

- A1、A2 的对调是在检查器调用对比算式的地方做的 [C15]。它证明的是方向判定对对调敏感；读取器自己的联合输出那一段，这一轮没有走到。服务器那一遍要走到 [N01]。
- 残差反号（A4）取的是外折已选修正方向取反 [C01]。只翻奇异向量的符号会被内积的符号抵消，不算同一种接错；这是第二轮终审指出的 [C16]。

## 6 我读了什么

- 全文：报告、验收计划、生成器、P1a 与 P1b 的原始输出、P1b 的报错、首次运行前记录 [C01][C17][C07][N01]。
- 部分：检查器第 60 至 108 行、第 140 至 197 行 [C18]。
- 没读：P0 的原始输出；后续服务器输入清单；报告的前两版和它们的回执 [N01]。

```access
READ  | pc | T5\cl1056_supp_cl1053_p1_construction
READ  | pc | T5\cl1053_dispatch_reader_positive_control
READ  | pc | T5\cl436_womd_reader_implementation
WRITE | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\*
READ  | pc | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md
READ  | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3
READ  | pc | T5\cl428_womd_addendum04_freeze
READ  | pc | T5\cl635_skills_release_active
READ  | pc | T5\cl958_reviewer_tools_v6\r3
FORBID | pc | T5\cl250_womd_eval_ledger_forward
FORBID | pc | T5\cl149_seed2_usability_gate
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\REPORT_CL1053_PC_STOP_R3.md | 8dbc3132303d2c16f1ae1e98316032c47fbf3f397971a9055f541fd788e88de4
C02 | sha | T5\cl1053_dispatch_reader_positive_control\DISPATCH_CL1053_READER_POSITIVE_CONTROL.md | c59f5830098627b720103f359c412881595504be20d34aa50b3970c1736279d0
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\CLAIMS_REPORT_CL1053_PC_STOP_R3.txt | regex ^RESULT: PASS$ | exactly 1
C05 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\before_run.txt | 1 | contains "2026-12-12T23:21:17"
C06 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\records\P1b.stderr.txt | regex ^AssertionError: P1b registered property not established$ | exactly 1
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\generate.py | e2cb5fe9e072e016b1fb248e9f2239b4a672bbefa7be76e629dc98e433ae6b5f
C08 | sha | T5\cl1056_supp_cl1053_p1_construction\check_menu_reach.py | 28583c44d883a4f959d95dfefcf53333ac1b7cac27422701b71df43393849d12
C09 | output | T5\cl1056_supp_cl1053_p1_construction\MENU_REACH_01.txt | regex ^P1a EXPECTED_S_MM 235\.0 OBSERVED_S_MM 239\.7 DIFFERENCE_MM 4\.7$ | exactly 1
C10 | output | T5\cl1056_supp_cl1053_p1_construction\MENU_REACH_01.txt | regex ^P1b EXPECTED_S_MM 555\.0 OBSERVED_S_MM 606\.0 DIFFERENCE_MM 51\.0$ | exactly 1
C11 | output | T5\cl1056_supp_cl1053_p1_construction\MENU_REACH_01.txt | regex ^P1b OBSERVED_S_MINUS_N6_MM 35\.135 EXPECTED_S_MINUS_OBSERVED_N6_MM -15\.8$ | exactly 1
C12 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\REPORT_CL1053_PC_STOP_R3.md | 39 | contains "P1 的分层主轴放在与全部替换位移正交的方向，P2 仍沿真实替换轴植入"
C13 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\REPORT_CL1053_PC_STOP_R3.md | 18 | contains "0.574296"
C14 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\REPORT_CL1053_PC_STOP_R3.md | 19 | contains "0.572989"
C15 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\check.py | 159 | contains "w4_swap=r.contrasts(N6,CE,S)"
C16 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 141 | contains "单翻奇异向量的符号会被内积符号抵消，不能当作同一故障"
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\ACCEPTANCE_CL1053.md | c8d12fcb70a86523d70042226960fbf84ca57f7cb7aa28bb9ed2ac2f89ea446c
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\check.py | 32472498250a7f0a2c7c2e41481197182c3e0a2843cb2ecc1ac4263a16d907fe
N01 | nocode | 统筹的结论、要求、范围、推断与阅读说明
```
