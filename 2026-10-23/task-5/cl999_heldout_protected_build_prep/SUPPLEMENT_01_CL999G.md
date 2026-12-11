# CL999G 补充 01：答复第 0 步的三处缺口；先按摘要比对两份 H5 的写出代码（不打开留出 H5），写 v₀ 与数值 L 的无标签复算脚本、留出标签读取器与开发集正对照，交回摘要；运行另由补充 02 按摘要绑定 [C04][C05]

Tier 1 - 判错的代价是接标签时缺输入、读取器授权含糊或读错字段；恢复途径：本件只比对代码摘要、只写代码与合成测试，不读任何标签，不运行复算，可重做。
Action: read-only
写于 2026-12-08 18:08，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\cl999g\REPORT_CL999G_STEP0.md` [C02]。[N01]

## 0 把关

- 停得对，三处缺口都有原件为据 [C02]。规格第 8 条各项在 a1 都有对应文件，接受。[N01]
- 负责人 18:03 决定做开发集真标签正对照，并规定了做法与前置 [C08]；18:07 更正了前置一句 [C13]。本件按两者改写。[N01]

## 1 前置：按摘要比对两份 H5 的写出代码

- 不打开留出 H5 [C13]。只按摘要比对留出受保护构建（CL999C）写 H5 所用的代码与开发集 H5 的写出代码；写出代码不同就停下报告 [C13]。[N01]
- 开发集一侧的结构元数据（两个字段的名字、形状、dtype），在第 4 节正对照那次经 `check_split`、记日志的读取里一并读出并报告 [C13]。[N01]

## 2 v₀ 与数值 L：接标签之前另行无标签复算并封存

- O8 要 v₀ [C04]，B1/O17 回归要 rank(L) 与 rank(v₀) [C05]，B3 要数值 L。登记第 1.5 节要求接入标签之前的各项都已封存 [C06]。所以接标签之前，用 a1 绑定的同一套代码根与配置，在无标签批次里把每个评分合格窗的 v₀ 与数值 L 算出，单独写一个封存件（带摘要清单），不在接标签进程里重读。[N01]
- 运行条件与 a1 相同：Landlock 读取隔离，含拒读探针（读到即拒）[C09][C10]；在 strace 下运行，轨迹写进私有根 [C11]。之后照 CL999F 补充 01 [C12]，对轨迹里禁用片段的命中按白名单分类（甲代码根、乙 scenarionet 两个文件、丙解释器环境）。白名单外为 0 才算通过，否则停下报告 [C08]。[N01]
- 对账：由数值 L 按登记分档 [C07] 得出的档，必须与 a1 已封存的 L 档逐窗完全相同，任一窗不同即停；窗口键顺序与 a1 相同。新封存件的摘要随接标签前那次推送加时间戳。[N01]
- 本件只写复算脚本和启动脚本，用合成输入自测，交回摘要。不在真实批次上运行。补充 02 会把 Action 绑到这份脚本的摘要上，届时才运行 [C08]。[N01]

## 3 标签读取器

- 规格不许改名借用开发集读取器 [C03]。新写一个读取器，只开 `center_gt_trajs` 与 `center_gt_trajs_mask`，只取前 30 帧，只读给定键的窗。[N01]
- **留出模式。** 构造时必须给出已签 7b 批准记录的摘要与负责人签的接标签放行单的摘要，两者都要逐字节核对磁盘上的文件；再核放行单里写的封存清单摘要等于 a1 的值。任一不符就不打开 H5，这项检查不得放松 [C08]。放行单由我随 WALK 起草，负责人签；演练用替身放行单。[N01]
- **开发集模式。** 读取经 `check_split` [C08]。先判断路径是否精确等于绑定的开发集 H5 路径，不等就在打开之前拒绝；路径相等才算摘要，与绑定摘要不符也拒 [C13]。要有单字段违例测试：把开发集模式指向演练根里的一个替身文件，必须在打开之前被拒 [C13]。任何测试都不得以真实留出 H5 为目标 [C13]。[N01]

## 4 开发集正对照

- 选一批开发集窗口。新读取器开发集模式读出的未来轨迹与掩码，与已有开发集读取路径读出的逐位比较，只报相同与不同的计数，不报任何值 [C08]。[N01]
- 读取前在 cl149 的开发集访问日志记一条 [C08]。本件只写对照脚本，交回摘要与窗口的选法；补充 02 绑定摘要后才读。[N01]

## 5 访问记录（留出）

- 位置：T5 下新建 `cl999_heldout_protected_build_prep\access_log_ho7b\HO7B_LABEL_ACCESS_LOG.md`（只追加）。格式每次一条：序号、PC 时刻、241 时刻、放行单摘要、读取器摘要、封存清单摘要、目的“唯一一次接标签”、读取窗数（读后补一行）、退出码 [C06]。打开 H5 之前先写前半条，读后补后半条；不写任何结果、路径或报错正文。演练写到演练根里的同名替身文件，不碰正式文件。[N01]

## 6 交回

- 交回：第 1 节的写出代码摘要比对结果；第 2、3、4 节三份脚本、启动脚本及合成自测的摘要与原始记录；开发集对照窗口的选法。之后停下。[N01]
- 下一步归我：补充 02 按摘要绑定，放行复算与开发集对照的运行；之后照 CL999G 第 1、2 节写入口、做 A、B、C 演练。[N01]
- 停下的情形：写出代码不同；要读任何标签或数据值才能往下做；要放松留出模式的授权检查。不懂的地方停下问，不猜。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec2
READ   | pc  | T5\cl949_heldout_v1_1_scripts\exec_r2
READ   | pc  | T5\cl413_rulings_1635_freeze_heldout
READ   | pc  | T5\cl439_heldout_blind_final_fit\out
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl999_ho7b_decision
READ   | 241 | /home/thsxw/cl999_glue_rehearsal
WRITE  | 241 | /home/thsxw/cl999_glue_rehearsal/join_build
```

```claims
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\REPORT_CL999G_STEP0.md | 5bd6641b45eff58dc2bb93df778f878f4a8c10d641762cccc81e8a41891ff660
C03 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 98 | contains "never a renamed split or a dev unlock"
C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 232 | contains "按锚点自车速度 v₀（m/s）另列三档"
C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 228 | contains "rank(L)、rank(v₀)"
C06 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "之后才接入标签，只读一次"
C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 149 | contains "1–26、27–52、≥53"
C08 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_1803.txt | 2 | contains "负责人决定：做开发集真标签正对照"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 595 | contains "abi = restrict("
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 609 | contains "the denied probe path was readable"
C11 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\launch\f_01_start_a1_241.sh | 20 | contains "strace -f -qq -yy -e trace=open,openat,openat2"
C12 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999F.md | e8c45e1018046c0fb564378efce08074d9f1568327883903b950d0eb977ae176
C13 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_1807.txt | 2 | contains "前置不再读留出 H5 的结构元数据"
N01 | nocode | gate of step 0, the owner's dev control decision and its 18:07 correction as applied, and my decisions on structure check, v0/L sealing, reader modes and the access record
```
