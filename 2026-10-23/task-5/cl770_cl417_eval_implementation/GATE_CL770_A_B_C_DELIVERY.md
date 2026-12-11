# CL770 把关记录：A0–A4、B 实现与 B7 合成演练、正对照覆盖计数，接受；三条后续决定

级别 2 - 写错的代价是带着一处没走通的环节进入两臂唯一的一次 F3 与全量打分解锁；恢复途径是本把关不放行任何解锁，真实放行前按真实代码重写走查与证据清单并送 GPT 一侧终审 [C02]。
Action: none
写于 2026-11-30 01:54，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4。输入：A 阶段报告 [C01]、B/C 报告 [C02] 及其回执；241 回执 3133、3187、3215、3216 与 3132；243 回执 3242；执行方的 A2/A3 落位检查器、A4 序列核对脚本、`metrics.py`、`d5.py`、`sealed_eval.py`、放行绑定说明；P1/P2 记录与删表。下游：真实评估的放行稿；正对照的设计修订。可能的花费：无。

## 1 结论

接受。两臂台账、自检与数据顺序核对都按冻结设计的判据通过；B7 在合成真值上按真实顺序跑通了九个阶段；正对照的覆盖计数我从原始回执独立重算一致。三处没有走通的环节已列入第 3 节，属于放行前要补的事，不是本次交付的缺陷。

## 2 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 两份报告与回执 | [C01][C02]；各自最后一份回执 | 本机摘要等于回执记录值，均 `RESULT: PASS` |
| A2 台账：模型身份 | 回执 3187 的两行 `ACCEPTED`；M_X v3 终态原件 [C03]；M_Y 终态原件 [C04] | M_X 用 f152b9e2…，等于 v3 终态记的末轮摘要；M_Y 用 c1a4580d…，等于 lineage 第 100 轮摘要；原生 run id 两臂各自相符 |
| A2 台账：口径与完整 | 落位检查器 `launch_241_a2_a3_once.sh` 第 115–147 行 [C05]；回执 3187 | 检查器逐项断言版本、工具包、cache 头、分区、存储方式与正式种子台账相同，批大小 128、highest、确定性开启；2,915 窗全覆盖、1,688,922 动作、每片摘要与 cache 绑定逐一核过。两臂都 `ACCEPTED` |
| A3 自检 | 检查器第 155–176 行 [C05]；回执 3187 | T5 轨迹 ≤ 1e−5 m、概率 ≤ 1e−6、Top-1 相同；置换与批次翻转 ≤ 1e−3 m、Top-1 相同；T3 补充 A、B 两组重复对照逐位一致——与设计第 252 行的容差逐项相符 |
| T3 补充逐输入表两臂摘要相同 | 回执 3187；CL143 种子 2 结果 [C06] | 两臂与种子 2 的逐输入表摘要都是 9c43fc…：种子 2 的汇总里所有扰动都逐位不变、最大差 0，说明模型完全屏蔽无效槽位，任何检查点都得到同一张全零表。不是复制错误 |
| A4 数据顺序 | 序列核对脚本全文 [C07]；回执 3133 | 预期顺序由绑定的 `base_dataset.py`、数据顺序种子、各根文件列表独立重算，运行记录里的洗牌轨迹只用来核状态一致；样本清单逐行等于预期且全在冻结名单内；暴露记录逐批为顺序下标。M_X 413,700 批、52,949,800 次 = 529,498 × 100；M_Y 411,100 批、52,620,600 次 = 526,206 × 100（我重算） |
| A0/B6 正式件前后复核 | 两份基线文件；回执 3132 与 3216 | 两份基线逐字节相同；两次 241 回执除时间、新根是否存在、剩余空间三行外逐行相同 |
| B5 D5 与 T3 | `d5.py` 全文 [C08]；设计第 126–188 行 | 逐条对照：每带新建 PCG64(20261120)、按 X、Y、其余对非空块各调用一次（系数为零也调用）、`numpy.var(ddof=1)`、SE 精确为 0 判零、退化重抽 > 1% 无带、第 7 型分位、端点公式、δ 与 c − δ 的系数、日表按 UTF-8 字节序、Y 块取负、未舍入的 Δ 比较。合成对照在 Δ 正负一个 ulp 处分支正确 [C09] |
| B3 Hdel 定义 | `metrics.py` 第 32–76 行 [C10]；设计第 50 行；CL173 `convert.py` | N_w > 14 时取 14 个槽位删除收益与 0 的较大者，否则为 0；与设计第 50 行一致，与 CL173 Gdel 只在可替换窗口、恰 14 个删除的约定一致 |
| B2 封存 | `sealed_eval.py` 全文 [C11] | 每阶段独立子进程、输出写入 0700 目录、对外只许五种状态与九种计数键；负例覆盖外泄字段、封存写失败 |
| B7 演练 | 回执 3215；执行方收尾核对 [C12] | 九个阶段按顺序、各自独立进程；主夹具 27 窗未来帧不全、边界夹具一整日无共同窗；未传入真实 H5、真实场景或场景清单 |
| C 覆盖计数 | 回执 3242 [C13]；删表 [C14] | 我从回执逐根重加：18 个根，X 57 录制、19 车日、6,270 窗；Y 69 录制、20 车日、6,670 窗。从删表独立推出：X 的 21 个训练车日里 06.28 的 veh-26、veh-38 两日 M_Y 也删了，剩 19 日、65 − 8 = 57 录制；Y 的 21 日里 06.14 veh-35 一日 M_X 也删了，剩 20 日、73 − 4 = 69 录制。工作量按历史规模线性外推（每臂两块共约 159 GPU 分钟，两臂合计约 318 分钟、约 111 GB），是估算 |
| 破坏性命令 | 范围记录 | 无删除标记；写入只有本任务新根与新文件 |

## 3 没有走通、放行前要补的三处，以及我的决定

1. **B3 与正式种子的逐值对照没有做。** 执行方认为要打开正式种子的已存打分输出，与“不读 dev 标签”冲突，于是没做。冲突是我写的派发造成的：B3 要用正式种子的表，第 3 节又说不读安慰剂数值。**决定：**这项对照放进真实放行，在封存内、读任何新标签之前作为第一步运行，只公布相等计数与最大差。理由：安慰剂本来就要在封存内用同一份 `metrics.py` 从正式种子的打分输出算，两臂与安慰剂的定义自动一致；对照查的是它与 CL173 一侧是否一致。即使那时发现不一致，两臂的打分输出已封存在盘，重新抽取不需要再读标签，可以恢复。被否的做法：现在单独开一次查看去做这项对照——多一次接触已存的 dev 打分输出，换来的信息与放在放行里相同。
2. **B4 的 CL169 store、特征表与 CL173 对新身份的映射没有做。** **决定：两臂不产生这些。**设计第 56 行 [C15] 禁止在重训模型上应用或重拟合任何策略、产生策略收益；重训只取 J、H、Hdel（第 253 行 [C16]）。P5 列的 CL169 store 与特征是为正式系统的策略线准备的，在两臂上不存在。所以两臂的同臂对账只绑定检查点、lineage、cache、台账、打分输出与本臂的 J/H/Hdel 切片。这是我对冻结条文的解读，写进放行的走查，进 GPT 一侧终审，由负责人对确切字节签字。
3. **真实 F3 的命令行第 259–270 行 [C17]、真实场景读取路径、真实 dev H5 的整文件摘要都没有演练或重算。** 走查补充 01b [C18] 已定：真实运行按 A1 → A2 的登记流程，A1 在真实场景与该臂真实台账上跑、不开 H5，任何 A1 停止都在读标签之前。dev H5 的整文件摘要在放行时、解锁之前由执行方重算并与登记值比对（A0 只核了大小、修改时间与 cache 头记录的容器摘要）。

## 4 已知小缺陷（不影响接受）

- A 阶段报告 [C01] 第 24 行写“A3 的真实检查仍待运行”，与同一报告第 22 行及回执 3187 的终态通过矛盾，是早先草稿留下的旧句。以回执为准。
- A 阶段报告 [C01] 第 7 行记“用户在本轮允许 GPU1 在显存足够时与其他账户共卡”。这是负责人直接在执行会话里说的，我没有原话记录；共卡没有影响数值，A3 的 T5 重复前向逐项在容差内。

## 5 下一步

- 正对照可行：X 6,270、Y 6,670 个合格训练窗口，19 与 20 个车日 [C13]，与 dev 的块日数相当。我写设计修订（训练窗口清单、同一 D5 构造、预期方向与判读），连同第 3 节的放行走查一起送 GPT 一侧终审，再交负责人签字。
- 训练窗口的 cache 与台账是无标签、可重做的工作，约 5.3 GPU 小时（估算），可在修订审阅期间先建。

## 6 我读了什么

全文：两份报告；A2/A3 落位检查器 [C05] 第 108–185 行；A4 序列核对脚本全文；`metrics.py`、`d5.py`、`sealed_eval.py` 全文；放行绑定说明与解锁计划；回执 3133、3187、3242 全文；回执 3215 前 400 字符；回执 3132 与 3216 逐行比较；两份基线文件比较；C 的范围计数；删表；范围说明前 400 字符与扫描标记统计。部分：B7 的 `b7_prepare.py` 第 80–135 行（上一轮读过）。未读：`b7_stages.py`、`b7_flow.py`、`d5_reports.py`、`release_provenance.py`、`test_d5_oracle.py`、`count_train_ego_coverage.py` 与 243 的四版计数脚本——它们是演练与计数的工具，本次接受依赖的是它们的回执与我对回执的重算；真实放行时，凡进入真实流程的代码逐行读。

```claims
C01 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_A_RESUME.md | c401665db14486cf5640468a901e9affc9d8282b21d10f2a904855393edee489
C02 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md | 977df852221160084cca8e11681a8d333837da04ac6c4116d929388470aa5180
C03 | output | T5\cl645_cl417_mx_v3_terminal\originals_3030\terminal.json | regex f152b9e28de74018e1db3a1776eba1aa372a335eeaef5ef9d16b4cfe624ce24d | exactly 1
C04 | output | T5\cl765_cl417_my_terminal_and_handoff\originals_3131\terminal.json | regex c1a4580d1781a5002ea88ce34504c4a08a479b4c0ba6aecf78e0c61790bfd1e3 | exactly 1
C05 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\launch_241_a2_a3_once.sh | e8bc457ddbe63995f8bbcd507014cbb2d3063ce19938b4b7d560f6595452bb8c
C06 | sha | T5\cl143_t3_supplement\results\cl143_per_input.csv | 9c43fc782fecfa5d933c974cbdf0c28a041759f125d4889e25877a8241a515a6
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3133_10.4.42.241\stdout.txt | ec907a9526a4913e37901f5135a65ea221ff1228876b4bf3b3be79a7f2cc5411
C08 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 10 | contains "DELTA_MM = 3.1852250056378315"
C09 | output | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\records\d5_oracle_first.txt | regex CL770_D5_T3_SYNTHETIC_ORACLE_PASS | exactly 1
C10 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 72 | contains "hdel = max([0.0, *removals.values()]) if count > K else 0.0"
C11 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md | 14 | contains "以父目录独占、受限权限、子进程隔离"
C12 | output | T5\cl770_cl417_eval_implementation\cl770_resume_01\verify_b7_closeout.txt | regex PASS B7 stage order | exactly 1
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3242_10.4.42.243\stdout.txt | 3a93b5c0d7a9ab26a292fced09df77de0b9d08f417d02f673ef74a21b3d6f466
C14 | sha | T5\cl417_exposure_retraining\lists\DELETION_SETS.json | 36d927e286097baae1e4b4963b964078d45a04af35336dc0c1652820cf696d83
C15 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 56 | contains "禁止在重训模型或新折上应用或重拟合"
C16 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 253 | contains "重训评估只取 J、H、Hdel"
C17 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 263 | contains "truth = H5Truth('dev', a.h5, a.cache, PURPOSE, unlock)"
C18 | sha | T5\cl768_cl417_eval_prelaunch\WALK_CL417_EVAL_20261129_ADDENDUM_01b.md | d28be6f38274607369a81e5cf83368f1daf6511b389abb61c0ea99f2ef31c352
```
