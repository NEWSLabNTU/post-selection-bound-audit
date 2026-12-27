# 派发 CL1053：读取器的正对照（植入信号）——PC 上先做故障表与植入真值生成器

Tier 1 - 判错的代价：正对照设计有漏洞，W4 或 W2 接反时仍然通过，要到主读取放行那一关才发现；恢复途径：本件只放行 PC 上的合成运行，不连服务器、不读真值，可以重做 [N01]。
Action: none

写于 2026-12-12 23:12，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\REPORT_CL1036_D.md` 的会话（读取器线）[C01]。

- **发出条件：** 负责人转发本件即可；负责人的话是“先排正对照方案” [C02]。本件不批准任何服务器动作、真值读取或冻结 [N01]。
- **支撑的论文句：** NDPNet 与 DenseTNT 在 WOMD 上的 W4（N6 减 C-eval）与 W2（S 减 N6）读数 [C03][C04]。正对照要证明的是：读取器在信号存在时读得出来、方向不反 [N01]。
- **检查纪律 v4** 随附 [C05]。可以用子代理或工作流；代理的结论不直接采用，进入交付的每一点由你保存的脚本重新得出并打印观察值与期望值；交付附代理工具调用的范围记录；代理同样受纪律第 13 条与本件访问块约束 [N01]。

## 0 统筹的错

我在合同 r3 的设计页里写了“臂接反和符号反没有实测的植入信号来挡” [C06]。这句说重了。你的丁段已经有合成的植入检查，我在 CL1042 里也接受过 [C07]：对比算式的符号 [C08]；单窗收益反号被拒 [C09]；经过拟合的植入信号，以及对调矩阵被拒 [C10][C11]。真正缺的是下面第 1 节的两样 [N01]。

## 1 现在缺什么

- **甲。** 一张完整的故障表：在读取器的各个接口处各注入一种接错，看现有检查拦不拦。现有检查覆盖了其中几种，没有逐种列过 [N01]。
- **乙。** 在真实的无标签输入（正式账本、K31 特征、真实的嵌套拟合、正式规模）上，用植入的合成真值走完整条链。现有的植入检查用的是 20 个合成窗 [C12]。合同也写明，现有的植入程序不能为这两个新模型的 N6 和 S 读取器作证 [C13]。

本件做甲的全部，和乙在 PC 上能做的部分。乙在服务器上的那一遍，等正式账本的位置和回读状态报回来之后我另发派发 [N01]。

## 2 甲：故障表（PC，合成输入）

对当前候选 [C14]，在下列每个接口各注入一处接错，其余不动。每行给：注入点的文件与行、现有哪条检查输出覆盖它（没有就新增一条）、注入后的观察值与期望值 [N01]。

| 编号 | 接错的情形 | 性质 | 保护什么 | 必须判不过的例子 |
|---|---|---|---|---|
| A-1 | W4 的两臂对调（C-eval 当成 N6） | 植入正信号时 W4 点值为正；对调后为负，检查拒绝 | 主终点的方向 [C03] | 对调后仍报通过 |
| A-2 | W2 的两臂对调（N6 当成 S） | 两个植入情形下 W2 的符号相反（见第 3 节 P1 与 P2）；对调后两个符号一起翻，检查拒绝 | 关键次要终点的方向 [C04] | 只在一个情形下检查符号 |
| A-3 | 收益的符号反了（动作误差减基线误差） | 全部臂的收益变号，检查拒绝 | 收益的定义 [N01] | 只有单窗检查拦、汇总不拦 |
| A-4 | 残差的符号反了（真值减预测），修正往反方向走 | 植入方向信号时 N6 的收益为正；反向后为负，检查拒绝 | N6 的修正方向 [N01] | 反向后 W4 仍为正 |
| A-5 | 校准用了外折的场景 | 检查能认出外折场景进了校准拟合 | 嵌套折 [C15] | 混入一个外折场景而通过 |
| A-6 | 弃权窗的总收益记成零（应为 C-eval 的收益） | 弃权窗的 S 总收益等于该窗 C-eval 的收益 | 合同的反例表 [C16] | 记零而通过 |
| A-7 | S 在“原输入加替换”上取最大 | S 只在真实替换里取第一个最大 | 合同明文 [C17] | 把原输入加进去而通过 |
| A-8 | 两颗种子的账本对调 | 每颗的读数绑定它自己的账本身份 | 种子身份 [N01] | 对调后通过 |

已有检查覆盖的行，写明是原始输出里的哪一行，不用重做；只补没覆盖的 [N01]。你认为还有我没列的接错情形，最多加三行，各写它防的损失 [N01]。

## 3 乙：植入真值生成器（先在 PC 上做）

**性质**

- 合成真值只由无标签的量和一个写明种子的随机数生成器算出：账本里的 S0 路径与替换路径、F0 特征、速度分层。生成器不打开任何标签路径；用审计钩子证明 [N01]。
- 三个情形，同一批窗口、同一套折 [N01]：
  - **P0 空信号。** 真值等于 S0 的 Top-1 路径，加一个只随速度分层变的偏移，再加独立噪声。性质：W4 的带下端不大于零。它防的是管线自己造出收益（例如标签漏进特征）[N01]。
  - **P1 方向信号。** 在 P0 之上，残差沿该分层的主轴加一项，它的符号由 F0 特征的一个事先写定的线性函数决定；做两个幅度，大的是小的两倍。性质：两个幅度下 W4 的带下端都大于零，且大幅度的点值不小于小幅度的；这个情形里真值落在 N6 走得到的方向上，W2 的点值不为正 [N01]。
  - **P2 菜单信号。** 对一个由 F0 特征事先写定的窗口子集，真值等于某个真实替换的 Top-1 路径加噪声；选哪个替换由带种子的规则定，不看任何收益。性质：W2 的带下端大于零 [N01]。
- 每个情形另报一个数，不设门槛：读取器拿到的收益占“已知植入方向时能拿到的收益”的比例；后者由你的检查器独立算，不经读取器的拟合代码 [N01]。门槛等数报回来我再定 [N01]。
- 噪声幅度、信号幅度、子集规则、随机种子都在首次运行前写进验收计划 [N01]。某个性质按这个构造做不到时，停下说明原因并给替代构造，不改性质 [N01]。

**这一段做什么**

1. 写生成器与检查器，在 PC 上用合成输入、正式规模的窗数跑通三个情形，并把第 2 节 A-1、A-2、A-4 在这三个情形上各跑一遍 [N01]。
2. 报每个情形的墙钟时间与内存峰值，说明是哪台机器、几个线程 [N01]。
3. 列出服务器那一遍需要的全部输入：每个模型、每颗种子的正式账本与特征各要哪些文件，读取器从哪个入口启动，要写到哪里。只列名称与用途；位置我从账本线的回件里取 [N01]。

## 4 交付与约束

- 交付一份报告、验收计划（首次运行前记摘要）、原始输出，报告末尾附 claims 块并通过 commit_gate；交付后停步 [N01]。
- 候选只在新目录里改，丁段的文件不动 [N01]。CL1042 第 3 节带下来的三条，和合同 r3 冻结后的规格改动，不在本件范围，仍等我的下一份读取器派发 [C07][N01]。
- 不连服务器，不读任何真值、留出、封存或确认集的路径 [N01]。
- 需要访问块以外的文件：一次列全，其余照做，不用停 [N01]。
- commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 第 0 步：核本件旁边的 CLAIMS 文件末行是 RESULT: PASS，记录的摘要等于你收到的字节；第 0、1 节哪一条与文件矛盾，指出文件与行，那一条先不做 [N01]。

## 5 我读了什么

- 这一轮读的：丁段原始输出里植入与接反的各行；检查器里植入信号的那一段；CL1042 把关记录的抬头与第 2 至 4 节 [C18][C19][C07]。
- 丁段候选 `reader.py` 我在 CL1042 时全文读过，这一轮没有重读 [C14][N01]。
- 没读：检查器的其余部分；夹具 [N01]。

```access
READ  | pc | T5\cl1053_dispatch_reader_positive_control
READ  | pc | T5\cl436_womd_reader_implementation
WRITE | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\*
READ  | pc | T5\cl1042_gate_cl1036_d_reader_admission
READ  | pc | T5\cl1051_design_contract_r3_and_second_review
READ  | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3
READ  | pc | T5\cl428_womd_addendum04_freeze
READ  | pc | T5\cl635_skills_release_active
READ  | pc | T5\cl958_reviewer_tools_v6\r3
FORBID | pc | T5\cl250_womd_eval_ledger_forward
FORBID | pc | T5\cl149_seed2_usability_gate
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\REPORT_CL1036_D.md | cfde9557184d0c2d7a833e546e975a7aea6d4b208ec4f609ac9cf427fd8617e7
C02 | ruling | T5\cl1053_dispatch_reader_positive_control\USER_INSTRUCTION_20261212_2308_POSITIVE_CONTROL_PLAN.md | 5 | contains "先排正对照方案"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 56 | contains "Tests realized residual-direction correction beyond calibration"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 57 | contains "W2 is signed with no prescribed ordering"
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | T5\cl1051_design_contract_r3_and_second_review\DESIGN_NDPNET_DENSETNT_WOMD_R3_20261212.md | e1e68cab5a5a922893ad5f24f17463e1ce700a2a463f7c2d7043e592c7d7550c
C07 | sha | T5\cl1042_gate_cl1036_d_reader_admission\GATE_CL1042_CL1036_D_READER_ADMISSION.md | 4e4aac4e3e399b1c31fbbbeb7c6dd6f07d74090a5b7fa57d406ef40418cf1910
C08 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 90 | contains "R6 planted contrast sign observed"
C09 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 65 | contains "R6 reversed sign observed AssertionError expected AssertionError"
C10 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 138 | contains "R11 joint observed"
C11 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 144 | contains "R11 swapped matrices observed AssertionError expected AssertionError"
C12 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\accept.py | 274 | contains "rows = f.roster(seed)[::-1][:20]"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 76 | contains "Existing template cannot certify these new-model N6/S readers"
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | b9c10bb6ab9f589e8e1fef1ee29e253ec9e42b71eb30a14b5aab8685abea3efd
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 44 | contains "exclude both from standardization, calibration residual construction and ridge fitting"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 123 | contains "setting abstention total gain to zero (D10 fails)"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 46 | contains "Never add S0 to the maximization or depend on SQLite lexical collation"
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | fa88c05a88fa570ef22de51217d8d77e553190f4666f620c9902db211641acfd
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\accept.py | 9f77c511ade38af8810dea84345e64381b6f60cc95ab0bdf04ae7f01da0bdef4
N01 | nocode | 统筹的派发要求、设计、范围与阅读说明
```
