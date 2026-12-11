# 把关记录：CL799 启动前停止（停得对，错在我的 P4）与 CL770 补充 02b（接受）

级别 1 - 写错的代价是训练台账按一条与冻结工具和打分代码都相反的动作规则重建，或接受一份比对不足的合成证据；恢复途径是台账尚未启动，02b 可整轮重做。
Action: none
写于 2026-11-30 13:09，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4。输入：CL799 停止报告 [C01] 与预核原始输出 [C02]；02b 报告 [C03]、原始输出 [C04]、逐窗比对结果 [C05]、合成动作表 [C06] 与窗口表 [C07]。下游：CL799 补充 01（本目录）。可能的花费：无。

## 1 CL799 停止：执行方对，我的 P4 错

- **工具行为（已核）。** 冻结的 CL131 台账按 `semantics.enumerate_actions` 枚举动作 [C08]。S0 之后，每个已占的非目标槽位都列一个删除动作 [C09]；有候选时才列替换。所以 N = 3 的窗口有 3 个删除、N = 14 的窗口有 14 个删除。预核原始输出的四行与此一致 [C02]。
- **打分代码要求这些删除动作存在（已核）。** `metrics.py` 对每个窗口的期望动作集，先列槽位 1 到 min(N_w, 14) 的删除 [C10][C11]，再列替换；实际动作与期望不一致就拒收。不写这些删除，打分会拒收全部 N_w ≤ 14 的窗口。
- **对 H、Hdel 没有影响（已核）。** 设计规定 N_w ≤ K 时 H 与 Hdel 都为 0 [C12]；删除动作存在，但不进入这两个量。dev 台账用的是同一个工具包，所以训练台账照写，正好保持与 dev 同口径。
- **我的错。** CL799 第 2 节 P4 写的是"否则无删除与替换"。`metrics.py` 第 50–52 行我在 CL770 把关时读过 [C10]，写派发时没有拿 P4 去对照它，也没有读 `semantics.py`。这是今天第二次犯同一类错：派发里写的预期没有对照绑定代码（第一次是补充 02 的 L_w）。
  - **按规则 8 改成机制：** 我写的性质不再给出绑定工具产出的具体结构，只写"等于绑定工具在 file:line 的产出"，并带 claim；具体结构由执行方在第 0 步用冻结工具预核。这次执行方做的正是这一步，所以错误在启动前就被挡住了。
- **决定：** 删除动作按冻结工具写入原始台账，P4 改为"台账动作集等于冻结工具的枚举"。由补充 01 下达。这一项不触及科学约束，不需要负责人另行裁定。

## 2 CL770 补充 02b：接受

| 项 | 来源 | 结果 |
|---|---|---|
| 交付摘要清单 | `sha256sum -c` | 全部 OK |
| 6 窗 J、H、Hdel 逐窗相等 | [C05] | 6/6，最大差 0 |
| 我从合成动作表独立重算 | [C06][C07] | J 取 S0；H 取 0 与替换 D 最大值中的较大者；Hdel 在 N_w > 14 时取 0 与删除 D 最大值中的较大者。6 窗全部与两侧一致 |
| 覆盖情形 | [C06][C07] | N = 3、N = 14 结构零（含 3 个与 14 个删除），N = 15、L = 1，并列，全负，正负混合；两个车日各两个录制 |
| 单侧改动必须失败 | [C03] | 改 CSV 中的一格会被 `metrics.py` 的窗口汇总一致性检查拒收；在切片副本上做同样改动，比较器检出该窗 H 差约 1e−6 mm。两条路径都证明比较能失败 |
| convert 拒收不合规删除 | [C03] | `G_del_mm != D_mm` 退出 1，不写切片 |
| 范围 | [C03] | 无删除、无 SSH，没有打开真实数据 |

**一处观察（不影响接受）：** 合成值都是 1/16 的整倍数，二进制下精确。H、Hdel、J 都是取存储值或取最大值，不涉及累加，所以舍入次序带来的差异本来就不会出现，这一点不削弱结论。

```claims
C01 | sha | T5\cl799_cl417_positive_control\cl799_build_01\REPORT_CL799_TRAIN_WINDOW_LEDGERS_STOP.md | 308bc13376575dc9fdd4b2e5c03613ae3f64768ce15111126d5a1e93ac2b5062
C02 | sha | T5\cl799_cl417_positive_control\cl799_build_01\records\preflight.stdout.txt | 88d079b1069bc47f63ed40b67e37bb836165f8eaa5119fd258331d03f1094575
C03 | sha | T5\cl770_cl417_eval_implementation\cl770_supp02b\REPORT_CL770_SUPP02B.md | 69dac5a0bc3186a86314f936f06bffe4a25202cec2ab85713e12b92dc6b01e3c
C04 | sha | T5\cl770_cl417_eval_implementation\cl770_supp02b\records\00_run.stdout.txt | adc8d1fe3b7641331d43870c3bbc83615d0ec06e7968e8b6a2ea10a1ae839e82
C05 | sha | T5\cl770_cl417_eval_implementation\cl770_supp02b\records\comparison_01\positive_comparison.json | f3739326779ee32c7dee973286dc2df3c0b6e2830ac695260d1899ead44dc002
C06 | sha | T5\cl770_cl417_eval_implementation\cl770_supp02b\fixture\actions.csv | 5899014b3dd9cac757b96396de4c2d5bc32605956cb0985f8db3b56cb89dca72
C07 | sha | T5\cl770_cl417_eval_implementation\cl770_supp02b\fixture\windows.csv | ca21d3c252868b1addd34262f1dc44a0e9b43fb86146c22ba92f34885b8825ac
C08 | line | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 35 | contains "return S.enumerate_actions(meta['slot_ids'], meta['cand_ids'])"
C09 | line | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | 32 | contains "acts += [(A_DEL, o, -1) for o in range(1, nv)]"
C10 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 50 | contains "occupied = min(count, K)"
C11 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 51 | contains "for slot in range(1, occupied + 1)]"
C12 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 50 | contains "N_w ≤ K 时两者均为 0"
```
