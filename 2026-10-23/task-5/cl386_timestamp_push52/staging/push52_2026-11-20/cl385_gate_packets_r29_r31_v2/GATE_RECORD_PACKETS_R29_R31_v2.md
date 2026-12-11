# 把关记录：第 29–31 轮材料包 v2（最终把关）

写于 2026-11-20 01:06 之后（UTC+08:00）。把关：审查方。留出集清单条目、数据与结果、sealed、WOMD 评估真值，都没有读过。

## 被审文件

```
T5\cl373_draft_packets_rounds_29_31\out\PACKET_ROUND29_v2.md f3734ae37ac5c261aa04149e4509af19bb473632adfe712c11c10bb2aa99089f
T5\cl373_draft_packets_rounds_29_31\out\PACKET_ROUND30_v2.md aad13ad6fd1bb02f4c56c68179015c0dfec96a999495a3b36ff5de92387141bf
T5\cl373_draft_packets_rounds_29_31\out\PACKET_ROUND31_v2.md 9f0491fbcbaba304465b5dbc14d7a60945003a7f814dd15e2a6356df730b02d5
T5\cl379_precheck_rounds_29_31\RESOLUTION_R29_R31_v2.md 36d96d3bdda71722191aea0e2d6f0b76eba31e3ca27989668c15860f1726f7cc
```

## 结论

- **第 29 轮 v2、第 30 轮 v2：通过，原样发出。**
- **第 31 轮：v2 不通过，审查方改成 v2.1 后通过。**
  - 原因：v2 写于用户 01:02 裁定之前。它把 P1、P2、P3.2、P7、P8 写成"本轮不问、也不要回答方判断的待定项"，并把方案 C 写成"工作稿的做法"。
  - 01:02 之后，这五项已有裁定。回答方要据此回答 P3.1（重测句的限定）和 P9（第 1a 步缺键），所以必须把它们写成已定的背景。
  - 改了三处，见下文 G1。新文件：

```
T5\cl385_gate_packets_r29_r31_v2\PACKET_ROUND31_v2_1.md e400c8fda72fdff8534e61418fed358e6a232d394ded940c17a8485c90def5e1
```

## G1：第 31 轮 v2 → v2.1 的全部改动（审查方所改）

1. **第 3 行。**
   - 原句："Other pending items are outside this consultation; do not adjudicate their applicability or record-keeping choices."
   - 改为："Other pending items are outside this consultation. Five of them (P1, P2, P3.2, P7 and P8) were ruled on 20 November 01:02; the parts relevant here are stated below as settled context. Do not reopen them."
   - 同一行的来源说明后加 "(R0102 is the 20 November 01:02 ruling record, items 3–5)"。
2. **第 25 行末两句。**
   - 原句："The working draft applies the formulas at both amplitudes but only the 0.1 m S/S′ values enter retest readings. This supplies the operative context for P3.1/P9 without asking the respondent to decide the excluded applicability questions."
   - 改为："The formulas apply at both amplitudes, but only the 0.1 m S/S′ values enter retest readings. **20 November 01:02 ruling:** the 15:46 retest rewrite and option C (T′/S′) both apply to WOMD; at 0.01 m, T′ and S′ are reported as points with bands, descriptively only and outside every reading; H̄′/H̄ is reported as points only. [R0102, items 3–4; …]"
3. **第 60 行。**
   - 在出处前加："Under the 01:02 ruling, WOMD adds no separate approval field for these two sentences; a provenance note states that the wording is the same as Addendum 03, approved at 16:44."

除以上三处外，v2.1 与 v2 逐字相同，已用 diff 核过。v2.1 共 4,044 词。

三处新句都只陈述裁定，不写推荐，不写由谁提出。所依据的裁定记录：

```
T5\cl384_rulings_womd_p1_p2_p32_p7_p8\RULINGS_2026-11-20_0102_womd_P1_P2_P32_P7_P8.md fa0bf273126a4539d97ac867f6853cdc61095544a6148827b2897f3aa92eaa6a
```

## 核对表

审查方精读了三份 v2 全文：R29 共 334 行，R30 共 242 行，R31 共 185 行。

### A. 审查方回原文亲核

| # | 包与行 | 内容 | 来源 file:line | 结果 |
|---|---|---|---|---|
| 1 | R29:48 | CL254 的 E_T = −18.34 [−26.03, −10.66]，名义 98.75% 日级带；TR 51,814 条；2,915 个 dev 窗口 | REPORT_CL254 第 17–23 行 | 一致 |
| 2 | R29:46 | 训练集中 v0 < 0.5 m/s 的 4,585 条；拿不到录制身份 | REPORT_CL254 第 11–12 行 | 一致 |
| 3 | R29:36 | N6 六选一、S 三选一，都按 dev 点值最大；33/40 天；2,206 个非零窗中最大的 67 窗置零后由 +5.118 变为 +0.264 mm；标"仅开发集，不预示留出集" | HD 第 129、131 行；PACKET_ROUND27 第 21 行 | 一致；dev-only 的标注在第 36 行段首 |
| 4 | R29:28 | S 的联合选参与并列次序：较小 λ → 较大 α → P6；两套网格 | SPEC_CL253 第 75–78 行 | 一致 |
| 5 | R29:278；R30:172 | 留出集资格过滤前：dev-ID 两侧 14/13、训练-ID 两侧 26/1、dev 日期两侧 29/57；训练日期 44/86，未区分城市 | HD 第 17 行（27 个 ID 中 26 个在训练、14 个在 dev；86 个日期中 44 个在训练、29 个在 dev） | 一致；两包写法相同；只是切分清单的元数据计数 |
| 6 | R30:158 | 第一轮动作行权重在整张训练表上归一，不按日、不按录制再归一 | POL 第 126 行 | 一致 |
| 7 | R30:216 | nuPlan F3：共同可比较子集加全名单覆盖；配对 vehicle-day bootstrap 双侧 95% 上界 < 0；Top-1 ADE 对 CV、minADE@6 对 K=6 | ST 第 79–81 行 | 一致 |
| 8 | R31:47–51 | 第 1 步 R(0.01) ≥ R(0.1)，含等号；第 3 支 l ≥ 0.80、第 4 支 l ≥ 0.50（均含等号）；第 5 支 l ≤ 0 ≤ u ≤ 0.20，含端点 | N03 第 33、53、59、65 行 | 一致 |
| 9 | R31:29 | WOMD 可用性门：模型减 CV 的 95% 上端严格 < 0；第 1–8 项沿用 CL197 的取数 | S308 第 120 行 | 一致 |
| 10 | R31:109 | 第三颗种子先等训练结束、epoch 100 与独立前向账本，前两颗可在共同 pin 下先做 | S308 第 10 行 | 一致 |
| 11 | R31:11 | WOMD 的 W1–W4 各用 95% | WD 第 290 行 | 一致 |
| 12 | R31:33 | 补充说明 03 冻结版"适用对象为 nuPlan 三颗正式种子" | N03 第 7 行；R1658 第 19–23 行 | 一致 |
| 13 | R31:56–58 | 两句诊断句 | 16:44 记录"裁定的内容"；N03 第 45 行；WD 第 174 行 | 逐字一致 |

### B. 审查方核了包内的算术与前后一致

| # | 包与行 | 内容 | 结果 |
|---|---|---|---|
| 14 | R30:31、56 | X 的五个 ID 各 4、2、1、3、6 天，共 16 天；Y 的两个各 6、4 天，共 10 天；ID 17 只有 1 天 | 4+2+1+3+6 = 16，6+4 = 10，与第 31 行一致 |
| 15 | R30:35–38 | M_X 删 22 日、69 录制、1,006 分片，余 117、495、4,309；M_Y 删 23、81、1,184，余 116、483、4,131 | 两臂的合计都是 139 日、564 录制、5,315 分片，自洽 |
| 16 | R30:49 | 等块 e 中 X 日权重 1/32、Y 日 1/20；26 天等权残留 (6/26)m；Var(e) = (s²_X/16 + s²_Y/10)/4 | 按 e = (e_X + e_Y)/2 推导，全部成立 |
| 17 | R30:50 | e_13 = e_12 + e_23 | 由 e_ij = a_i − a_j 成立 |
| 18 | R29:276；R30:172 | 四个暴露二分指标 | 两包的写法一致（次序不同） |
| 19 | R29:28；R30:158 | 两处都写"10⁻⁶ mm 并列容差"，但对象不同（R29 是 N6/S 的选参，R30 是第一轮 G_direct/P_del 的选参） | 各自有出处（C253 第 78 行；POL 第 154–164 行），并不冲突 |

### C. 审查方逐句复读的检查

| # | 检查 | 结果 |
|---|---|---|
| 20 | 有没有推荐、偏向某个选项、写明某个做法由谁提出 | 没有。R29:148 与 R31:155 引往轮回答，只作事实出处 |
| 21 | 有没有用开发集的结构或结果去推留出集 | 没有。R29:66 只说两集的录制与车日结构不同；R29:36 标明仅开发集 |
| 22 | WOMD 与 nuPlan 之间有没有搬规则 | 没有。R29:190、R31:13、R31:29、R31:33 都写明了各自的适用范围 |
| 23 | 已裁定的有没有写成待定，未裁定的有没有写成已定 | 有一处，即 G1，已改 |
| 24 | 消解核对的 23 条状态与 2 条 NOTE | 审查方抽看了第 3、9、14、16、19 条对应的 v2 位置，与表中所述一致。两条 NOTE 不需要改 |

## 未核及原因

- 三份包里其余的引文行号，审查方没有逐条回原文核。依据是消解核对的逐条表（`RESOLUTION_R29_R31_v2.md` 第 11–33 行）和预审。这是按规程分工（11-18：长文的逐条核对可交 Codex，审查方做最终把关），不是核不了；如需审查方再逐条亲核，可以补做。
- 消解核对会话自述没有读禁止读的内容。只有它的自述可以证明，所以未核。

## 下一步

1. 第 52 次推送，在发出问询之前给今晚的文件打时间戳。今晚的文件包括：第 29–31 轮材料包与核对记录、审查方的初始看法 cl372、01:02 裁定、各把关记录。
2. 推送之后，把第 29、30、31 轮分别发给新开的 Codex 会话与 Fable 5.2。第 31 轮用 v2.1。
