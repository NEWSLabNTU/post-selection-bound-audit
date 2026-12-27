# CL1313 独立复核｜小增量能否与准确选择同时成立
Tier 1 - 误读人工正控会损害论文论证。保留原结果，限定可支持的表述。
Action: none

2026-12-16 台北时间。复核采用科研（10）CL1313 本机原件、同次合成汇总和主线总表只读观察。依据为 research-core CL635、research-analysis 和项目文档核验 v6。此稿供负责人判断，不发令、不重做正控、不变更许可。[C01][C02][C32][C33]

**结论。** 三组人工正控的汇总可信。这个例子里，策略能挑中合适的动作，但同信息的输出修正已取得几乎全部可兑现的纵向改善。它直接展示了两个比较回答不同问题。真实 Wayformer 的效应、跨架构一致性和 AutoBot 多对象留出结果仍待正式验收。[C01] 第 9–29、47 行，[C02] 第 225–242 行

## 一、人工正控的独立复算

| 核查项 | 原件与行号 | 结果 |
|---|---|---|
| 交付身份 | [C02] 219–223 | 本机总报来源 67/67、索引 136/136、压缩包 20/20 相符。云端一致性沿用交付方说明，未另作云端验证。 |
| 实际运行 | [C29][C04][C30][C31] 各第 1 行，[C39] 1–3，[C02] 225–231 | 同一进程 4776，约 205.2 秒，退出 0，首尾摘要闭合。三臂各 1,000 个同源虚构场景，打乱改变 500 条符号。表内区间属于相对恒速外推的门统计。 |
| 数字与代码 | [C05] 3–6，[C08] 64–80，[C09] 19–32，[C10] 10–46 | 已有主算和独算分别拟合，核对门、动作、折参数及八列。本次只从原汇总核五组恒等式与理论界，三臂恒等式最大误差低于 4×10⁻¹³ mm。无新增拟合。 |
| 适用范围 | [C12][C13] 全表，[C02] 222，[C34] 26–59，[C35] 1 | 两份清单各自核实，41 件共用。首读候选移除两个人工模块并把 paired.py 换为 paired_r3.py。正控不能替代第 7 项整个跨种子分析及受限实端验收。 |

### 为什么只有 0.129209 mm

**从构造推出上限。** 每折各速度组都有 10 个正号、10 个负号。植入沿纵向加减 80 mm。折外拟合的速度层纵向中位数仍为背景，横向观测及中位数不变。首选原生轨迹为零，所有合法替换都只改变纵向。故理想替换能把纵向残差消到零，留下的正是空白组校准后的横向误差。菜单序号 50、51 分别提供接近 −80、+80 mm 的位移，构造在所有窗口相同。[C06] 9–27、31–56，[C07] 30–43、92–121、217–245

令 J₀ 为原生平均 ADE，B 为 C-eval 相对原生的收益。由构造公式直接求 1,000×30 个帧范数的平均差，无须运行模型或重拟合。单位均为 mm。[C03][C02] 232–237

| 推导量 | 算法 | 结果 |
|---|---|---:|
| 原生损失变化 | J₀(植入) − J₀(空白) | +0.125723 |
| 校准收益下降 | B(空白) − B(植入) | 68.348512 |
| W1 的几何上界 | 以上两项相加 | 68.474235 |
| W4 实测 | N6 − C-eval | 68.345026 |
| W2 的几何上界 | W1 上界减 W4 | 0.129209 |
| W2 实测 | S − N6 | 0.129209 |

实测 W1 距几何上界约 8×10⁻¹³ mm，按数值精度视为贴合。N6 已取得该界的 99.81%。这里的界只针对这套合成构造与动作几何。它不等同于论文在真实数据中审计的事后上界，也没有估计所有前瞻策略的上限。[C02] 232–237，[C11] 64–72

**同一出手窗口内的另一种比较。** 横向背景不超过 20 mm，减中位数后绝对值至多 40 mm。即使只弃权一窗，整组平均距纵向上界也至少 0.04944 mm，据此可从汇总推知植入组每窗均出手。这是公式推论，未查逐窗日志。[C02] 235–238，[C06] 19–26，[C07] 115–121

每窗 31 个换出槽与两个换入对象构成 62 个替换，其中一半方向相反。保守取最小幅度 77.8 mm。错向时纵向残差至少 157.8 mm，相对理想动作每帧至少多损失 √(157.8²＋40²)−40 ≈ 122.79 mm。同窗同校准下，S 相对均匀随机替换的**期望平均优势至少 61.39 mm**，相对 N6 却只多 0.12921 mm。前者是解析下界，无随机抽样、无新实验。此例靠固定菜单把方向映到动作，无法说明真实模型利用了特定对象的信息。[C06] 36–54，[C02] 235–241

**论文用法。** 保留 B、W3、W4、W2 及双基线总量。空白转植入时，N6 相对原生的总收益只变化 −0.00349 mm，W4 却增加 68.345 mm。植入对打乱保留同折同速度的符号边际，更能说明对可预测关系的反应。真实结果中，小 W2 单独不足以区分选择失灵与输出修正已接近同等效果。同窗均匀替换的描述性对照先用既有许可内的结果，不补读，不设为首读前提。[C02] 232–242，[C16] 88–90，[C11] 70–74、84–86

## 二、正式出数与资源安排

| 主线 | 原件与行号 | 实测与判断 |
|---|---|---|
| Wayformer WOMD | [C14] 1–4，[C02] 223，[C11] 33–36、164–170，[C01] 25–31 | 六件已在 241 隔离收妥，两端摘要、退出相符。无需复传。现在补完整第 7 项、父端、分项失败保留及三读出件，按已签口径一次定版。辅助结果可后到。第一读尚未获准。 |
| WF-O 和 HP07 | [C15] 16–20，[C16] 55–68，[C37] 1–6 | MTR 06 验收且 GPU0 实际释放后，若 HP07 尚未就绪且有空档，先完成 O。若两项同就绪且 O 成为首读的最后依赖，建议合并报一次短任务调序。约 11 分钟仅为前向代理，另计装载和回读。原顺序在变更前有效。 |
| AutoBot 留出 | [C21] 15–37、49–54，[C22] 11–15，[C02] 214，[C25] 22–26 | H 未开。23:36 RAM 扣已知项后约 22.50 GB。44.06 GB 来自极端单窗的两项估算，不能据此认定必然内存不足。先用已有非敏感记录收紧上界，实际隔离、配额和其余成本同步处理，避免提前消费 H。 |
| DenseTNT WOMD | [C17] 7–15，[C18] 3–11，[C38] 9–18，[C02] 183–217 | 118 原任务已到 200/288，前两颗总检成功。按 23:36 的空间，原规划差约 2.013 GB，即使套用末批条件方案仍差约 13.43 MB，未计新增写入。按放卡实况分批，优先核实其他可迁冷数据。已处理归档的授权不外推为继续删除。 |
| DenseTNT 交接 | [C26] 1–2，[C17] 13–15，[C01] 37–39 | 35 B 样本与两端签收已核。服务器自主收发为设计及静态证据，约 29 GB 实件和断线情景未经验证。先完成 B1、B2 全部收货再按原令接 B3、B4。并行准备私表、B5、切源和主读，按实际到位情况合并送审。 |
| MTR WOMD | [C27] 1–12、27–32，[C28] 22–29，[C02] 119–182、210–213 | 23:36 台北，241 的 06 C 为 3,151 窗、1,746,989 动作。139 的 07 F 已收，C 为 124 窗、76,285 动作，未见 08 目录。139 时钟慢约 217 秒，速率用同机时差。 |
| 其他机器 | [C02] 93–118，[C01] 49 | 23:32 的 142 GPU0 MIG 未见占用进程，GPU1 有原 PID。133 有三个 CarlaUE4，243 有两个 Python 计算进程。未重新判定训练轮数或噪声分片。 |

**AutoBot 的最短补证。** 旧写入器使用未压缩 np.savez，每动作数值字段至少 7,233 B。若既有行政清单可证明覆盖同版全部分片且每窗最大文件字节为 M，则每窗动作数至多 floor(M/7233)，原始分片和一个轨迹临时副本合计至多 2M。这个界只替换两项，其他复制、解析、进程和工作区仍按原口径计。尚未查到 M。若旧件不足，优先提出原端仅核文件大小并返回合计件数和最大值的最小方案，超出许可再单列。不要为了估内存打开分片或索引。[C23] 79–106、162–168，[C24] 86–94、212–230，[C21] 19–25

**为什么暂时维持 07 后 08。** 按 23:36 累计吞吐外推，06 约 12/19 13:48 完算，另计回读。按两小时收尾、08 C 延用 07 速度，07、08 约 12/18 07:12 和 12/19 18:08 收齐。HP07 若在 06 收齐就上，按中速下端加 O 和训练校正前向，241 已排到约 12/20 23:19。139 共卡即使提前收齐，也未必提前含 W3 的整表。[C02] 209–214，[C20] 63–78，[C36] 13

原计算的零提前量取决于队列。若 HP07 后移，或 06 恢复较快速度，就用当时进度再评一次。原 UPDATE 的无 HP 例子里，共卡各保留六成吞吐，对完整路径的提前量随速度情景从约 0.56 到 4.13 小时，06 快速情景可到 11.90 小时。共卡吞吐尚无实测。不要仅凭显存推断提速，也不应让 139 等 06 验收才接 08。[C19] 13–19、26–32、51–58，[C36] 9–15

**当前建议无需新签实验。** 第二、第三模型以合格首读实际先后为准。若 O 是最后一项，比较提前 30–57 小时拿到顺序证据的可能收益与 HP07 的真实等待成本。正式评分是否可并行还要看 241 CPU、内存和隔离。已准程序沿原边界办理，暂不把任何生产完工时间写成论文数字日期。[C01] 27–47，[C16] 55–68，[C02] 210–216

复算与现场节选在同目录 [OBS_CL1313.txt](OBS_CL1313.txt)，独立公式见 [ceiling.py](ceiling.py)。本次未执行科研（10）的任何实验入口。文末 C 编号列出 T5 下的相对路径及 SHA-256。[C02][C03]

```claims
C01 | sha | T5\cl1313_keyan10\SUMMARY_CL1313.md | bf1792d099f360ef642187710e0d55464c746ce9f9d33a0984e788473327f02c
C02 | sha | T5\cl_mainline_review_1313_20261216\OBS_CL1313.txt | 39aecd78ea8f7d15ab7b4bb0435d19b4d84d2e29a1c1ed119733540fec7b7275
C03 | sha | T5\cl_mainline_review_1313_20261216\ceiling.py | 4f23aa813bfdace35589be6c23832e5ebd7dca358ca82c580e4eaaaa062e270f
C04 | sha | T5\cl1313_keyan10\WF-PC-CL1313-a01\result.json | 7d65db8d1c2e44186a3f2ef63ba5f40bda41c76c3fdbb6f5f2ed6426c16702d3
C05 | sha | T5\cl1313_keyan10\DIAGNOSTIC.txt | 0de22842f2b06474f26c78202bb7e21d147622b9690c156600d717fa3c294024
C06 | sha | T5\cl1312_keyan10\wf\artificial_r2.py | 01f4fdf5489afd41f651dd232cfa00c7bb5d824091806cf495a7913fcc736020
C07 | sha | T5\cl1313_keyan10\wf\readers39\independent.py | df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9
C08 | sha | T5\cl1313_keyan10\wf\readers39\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C09 | sha | T5\cl1313_keyan10\wf\readers39\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C10 | sha | T5\cl1313_keyan10\wf\ingress_r3.py | ed0c07e0ffd2714503b7f9a2905e1172c020ef400ee61629b824d2859c3f7672
C11 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C12 | sha | T5\cl1313_keyan10\wf\SOURCE.tsv | 8b6eec20822e9c72ce5476bc68ac1c0063fbf07daef1c8c0c0b16b68b4dd3b50
C13 | sha | T5\cl1313_keyan10\wf\FIRST_READ.tsv | b915ebc39bcd4aeff11f5f81c603ae8745e57ac57d3fdf520a3eac836a3de18a
C14 | sha | T5\cl1313_keyan10\work\WF_RECEIVED.txt | aca1d24037e79b786fe40ec5311eae863fd6bb6b70b41fdbadf6396b8e1f0570
C15 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C16 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\REPORT_CL1313_DENSE_r2.md | 65b426d0d4d7a346624c07e63b311f727c039e0b01e1a28279ae935489cb5207
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\option08.txt | edb2c3d45de7117e647517d932a4a2d0e7838d5507ad5d083b7adbac498c57b4
C19 | sha | T5\cl1313_keyan10\UPDATE.txt | 9c7416e4f22c85ca994382084134eb9d244d1cf4f62d2bdbd94a37e33415cf6c
C20 | sha | T5\cl1313_keyan10\work\late.py | 803cfc51da7bbc4633eb8cb52536f2a1f9bf7ade42eb484aba9c212006484172
C21 | sha | T5\cl1313_hp_origin\HANDOFF_CL1313.md | 28b8899d6f4b0c73716e14d842f37eb5753b6d14e5fe915eb550cfa890222418
C22 | sha | T5\cl1313_hp_origin\sizing.txt | 8d8361dd539072cdc187e7d9bd9e987385bdafd42f2088fca7453f71cd2c2a29
C23 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C24 | sha | T5\cl1312_hp_origin\changes\cl1307_hp_heldout\sources.py | 035b57895f5768abd4065b10a5131aaa546e980a857e836646fa4b8412435c04
C25 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C26 | sha | T5\cl1313_keyan10\work\LAB_CHECK.txt | a2df3865be901d62f752b1487d9ce9c0362887c27206f8641289efef7753d4cd
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312003_139.out | 39e637dd96a1d27c216fa33a1023d5920e32ab93bcc234f02e3d7b9cb65a13c0
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9648_10.4.42.241\stdout.txt | 61e5ec8c1dc14f266f066e871b6917866e903dfb66514c411adcfecc86ee0d25
C29 | sha | T5\cl1313_keyan10\WF-PC-CL1313-a01\start.json | 3077993f676916572ec7d2612f2381479ac88aac0b50f42e08093b4fe2f89d9b
C30 | sha | T5\cl1313_keyan10\WF-PC-CL1313-a01\end.json | e37132f9c6f4ad105ebd243adb340a9656d684edac21b0854a247ee93b03138f
C31 | sha | T5\cl1313_keyan10\work\pc_outer\exit.json | 89eff51b4f369142e3f67d6fc163d4781d57c62eda9862410e53d566d6da7449
C32 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C33 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C34 | sha | T5\cl1313_keyan10\wf\paired_r3.py | 7fa4a5c79975309892ca9d90376958502ab6ad51fb8f801192f32c1abcbbdbfa
C35 | sha | T5\cl1313_keyan10\wf\PAIR.txt | 0d5c9d0c47b845a6ad7b8361da6c2aaaa0ae939cf79978a8a390058bed475158
C36 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C37 | sha | T5\cl1307_keyan10\OWNER_HP_CL1307.txt | 694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\HANDOFF_CL1313.txt | 6606af6d4c1c82f9a938e789cd649f831897566be7d0d7bfa332bb29e75d2eb3
C39 | sha | T5\cl1313_keyan10\work\review_pc_evidence.txt | ff04ac7867699a85c02567ac78786b7cc846e31ae1f958cd1a5fdd1ccc04a046
```
