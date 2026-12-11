# 把关（r2；无 r2 的一份被提交检查拒绝，作废）：Codex 对修订 02 r5 的复审（REVISE，5 条 MUST）与对 MTR 设计页 _r6 的差异确认（REVISE，2 条）

Tier 3 - if this is wrong, Amendment 02 is registered with a forbidden Delta comparison or an undefined proposition, or the MTR page carries a false provenance note; recovered before the owner signs.
Action: none
Written 2026-11-30 02:20 by the CL779 reviewer. Reviews [C01][C02]; drafts reviewed [C03][C04]; revisions [C05][C06]. Nothing runs.

## 1 修订 02 r5 的复审（核对表：项、原文、结果）

| # | 意见 | 原文 | 判断 | 处置 |
|---|---|---|---|---|
| 1 | 第 4 节要求四个成分都对 Δ 读，但 O11 明禁对 Δ 比，可加性的 R² 无量纲 | 留出登记 11.11 节第 238 行 [C07]；第 3.1 节第 72 行把 N6 − C-med 定为主终点、S − N6 定为关键次要终点 [C08] | 成立，有价值：照原文登记就等于登记了一条被禁止的比较 | 序言改为“各按自己登记的参照读”；第 3 项点名两个终点；O11、O12 不进这一项；机制不对 Δ 比 |
| 2 | 混合结果下成分写什么没有定 | r5 第 4 节 | 成立，用来做强 | 两项各写出一句事先定的命题：H 在三颗系统里的带都高于 Δ；四项策略的三系统带都低于 Δ。不满足时逐项写位置，不写命题。Hdel、Hcomb 只作描述 |
| 3 | headroom 的指标与窗口域没锁 | 登记修订第 269 行“N_w ≤ K 时 H_w = 0”、第 259 行“日等权均值”[C09] | 部分成立：窗口域其实已经登记（全部打分窗，结构零计 0），复审没有读到这一行；r5 没有引用它，这是我的缺 | 直接引用第 259、269 行，Hdel 引第 271 行，Hcomb 引第 273 行，不新定义 |
| 4 | 缺带、缺点、零分母的出口 | 计划第 36、45、81、85 行；修订 03 第 5 节第 5 条 | 成立，属完备性 | 新加一段：NA 照登记原因报；带不可用时状态写“判不出”；比值要求两端都在且 Δ > 0；输入缺就不写命题；拟合失败写“未完成”；修订 03 覆盖的量照它的 (b)(c) 类 |
| 5 | 符号栏“no sign”与“unavailable”同时命中 | r5 第 3 节 | 成立，纯措辞，与论文无关 | 定先后：先判非有限，再判为零 |
| NIT | H 的 (a) 类不能推及 Hdel、Hcomb；节首注明固定句描述正式账本、发表照修订 03 | 修订 03 第 5、5A、6 节 | 采纳；第二条有价值，避免与精确比较冲突 | 已写进序言 |

## 2 MTR 设计页 _r6 的差异确认

| # | 意见 | 判断 | 处置 |
|---|---|---|---|
| a | [C04] 第 156 行仍写“每个登记读数实测比较”，与第 211、283 行冲突 | 成立，措辞范围 | 改为“对修订 03 第 5A 节覆盖的读数作两种装批的实测比较（噪声对照与非自车不在内）” |
| b | [C04] 第 5 行说第 10 节只换了绑定，实际 _r6 改了两条规则 | 成立，版本说明 | 第 5 行写明 _r6 改了第 3.2 条末句与第 3.6 条，并说明这两处是规则改动 |

两条都只改说明文字，不改任何规则；_r7 对 _r6 的差异只有第 1、5、156 行和一条新引用（脚本 diff）。我的判断：_r7 可以直接签，不必再走一轮复审。

## 3 我的错

修订 02 r5 引用 headroom 时没有回到登记修订原文去锁窗口域，所以复审以为没有定；第 4 节的序言把“对 Δ 读”写成了四项通用。都属于“写规则之前先读管辖原文”这条已有规则管的错，TALLY +1。

```claims
C01 | sha | T5\cl785_wayformer_amendment_02_r4\REVIEW_CL785_CODEX.md | faccd836ad6515a7afb0bf3cd3588bcffdb4f4894552d2a95bbd80f4ca2991ef
C02 | sha | T5\cl783_mtr_design_r10\CONFIRM_CL783_CODEX.md | 393f23245c1bd03d393fea457a96247b39deb481e0dc54f178e2654b1937b69d
C03 | sha | T5\cl785_wayformer_amendment_02_r4\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | bcfad16050330152765aeb9331da36f571dd897a911ec810b4916d809170b932
C04 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r6.md | 18181dd506a100ac60da8fe9dce4ab3482ab27eea50559275586e30c17f2fcce
C05 | sha | T5\cl785_wayformer_amendment_02_r4\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r6.md | ee01a7ed37d2333330be07770d4af5d27380fd8f08df522cb7fa3e4c53d43280
C06 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 238 | contains "不配带、不判四情形、不与 Δ 比较"
C08 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 72 | contains "主终点为 N6 − C-med"
C09 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 269 | contains "N_w ≤ K 时 H_w = 0"
```
