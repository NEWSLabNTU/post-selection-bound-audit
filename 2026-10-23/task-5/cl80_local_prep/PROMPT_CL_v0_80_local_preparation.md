# 执行任务 CL v0.80：串行运行期间的本地准备（只本地；不连服务器、不用 GPU、不启动云端合成、不冻结任何配置）

依据：`cl77_training_approval\INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md`（上位约束；SHA 见派发消息）；`cl76_supplement_6_7\PROMPT_CL_v0_76_2_supplement_batches_6_7.md`；`cl68_training_gates\` 两份 v0.68 草案；`cl67_training_gate_inventory\INVENTORY.md`；修订 v0.74（b1022060…，不改）；协议 V1.2（9e69eb48…）。用户 17:31 裁定：可以从讨论转入本地实现与测试；支持的是准备方案，不是配置冻结、遗漏接受、服务器执行或训练批准。

**总规则**：全部在本地；不连服务器；不运行任何 GPU 作业；不启动云端合成验证（CL v0.69 另批）；不改 `cl75_driver_v4\`、`stage_b*`、服务器上任何文件；**所有未决项留空并标「待裁定」，生成的任何文件状态均为 DRAFT_NOT_FROZEN**；不得凭记忆填写任何数值——每个数值附来源文件、SHA 与行号；找不到的写「未找到」。阶段 C 的只读轮询照常，优先级高于本任务。

## P1. CL v0.76.2 阶段 A
按 `PROMPT_CL_v0_76_2_supplement_batches_6_7.md` 执行（新工具、部署集副本、配置派生、测试含混合错误七例与 checker 非成功路径证据 (i)(ii)(iii)），交付其 `STAGE_A_REPORT.md`。阶段 B 不做。

## P2. v0.68.1 两稿与勘误衔接记录草稿
- 按 v0.79.1 §9 改写为 `cl68_training_gates\REGISTRATION_DRAFT_v0_68_1.md` 与 `TRAINING_CONFIG_FREEZE_SPEC_v0_68_1_DRAFT.md`（原 v0.68 文件保留不动）；逐条给出改动对照（旧文 → 新文）。
- 新建 `cl68_training_gates\ERRATA_BRIDGING_RECORD_v0_68_1_DRAFT.md`：正文用 v0.79.1 §8 的四段（含两条条件句与时间登记），绑定两份勘误原件的全 SHA（542c21104acf0031dbb124c33965c7e56f82d073dcbbf90bc3ae324f823fb08f、59779de2c9a1265bbea146c69d4e0be96874b85f748b9572bbf7d54b4da54066）与修订 v0.74 的确切版本；授权链由你从文件核出后填入：s* 决定记录（`task_E\v0_7\DECISION_RECORD.md`，核 SHA 7237dede…）、10/24 转换批准（v0.27，计划 SHA 29da9469…——找到对应文件后核）、H5 合同批准（CL v0.61/0.62 的提示与报告），逐条写路径、SHA、日期、状态原文；找不到的写「未找到」，不推断。
- 对条件句二，核对 Task A 的缓存与代码：缓存是否逐名义点保留映射/资格/身份、是否按名义时间筛选、筛选前是否存在跨点去重；只登记核对结果（成立 / 不成立 / 无法判断）与行号，不下结论。

## P3. 配置来源抄录与登记文件草稿（冻结规格 §2.1、§5、§6）
- `RESOLVED_MODEL_CONFIG_DRAFT.json`：AutoBot 在 UniTraj commit dea7c744 的 `configs/method/autobot.yaml` 与 `configs/config.yaml` 全部项，每项记 值 / 来源文件 / SHA / 行号 / 类别（上游默认 | 协议要求 | 偏离-待裁定）；协议要求项：past_len 21 / future_len 60 / max_num_agents 15 / roads 256 / points 20 / `remove_outliers=False`；batch size、种子计划、`load_data_workers` 标「待裁定」或「待试跑」。
- `REPO_LOCK_DRAFT.json`：UniTraj dea7c744、ScenarioNet d4acdb5f、MetaDrive fe54b033 的 commit 与各自本地 patch 清单（worker patch 2464fb2d… 及 patch 后 base_dataset SHA c190bd89…；Task C 适配器登记偏差）；archive 下的旧 patch 是否仍在生产链中生效，写「无法判断」而不猜。
- `CHECKPOINT_AND_OUTPUT_RULES_DRAFT.md`：按冻结规格 §5.2 与 v0.79.1 §3（主检查点 = 最后 epoch；dev 最优为密封补充；恢复只接受同一 config/data/code hash；输出目录固定）；SIGTERM 保存、GPU 外壳、输出预算、恢复测试列为「需实现证据」。
- `ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md`：相对上游 `train.py` 的每处偏离与零访问证据的登记表（内容以 S2B mini 已有证据为限，缺的写「待补」）。

## P4. 参照与评分器实现草稿（只本地、无模型、无 GPU）
- `reference_predictors.py`：按 v0.79.1 §4 实现 CV 与 K=6（闭式圆弧、减速模态、s0 = 0 处理、无可用帧对 → 不可用并计数）；单位核对（米、0.1 s）；手算单测至少：直线 CV；ω = +0.3 rad/s、s0 = 5 m/s、t = 3 s 的圆弧终点；减速模态停止时刻 s0/2 与停后保持；s0 = 0 六模态相同；锚点帧前一帧无效时取最近帧对并登记时间差；无任何帧对 → 不可用。
- `ego_scorer.py`：按 v0.79.1 §5——输入评估目标名单；逐条 H5 覆盖报告（有/无记录）；权威掩码按锚点身份从 `eligibility_v1_0_1.py` 217–253 行取 30 帧并与 H5 `center_gt_trajs_mask` 前 30 帧核对，不一致 → 报告并停；Top-1 ADE / minADE@6 / 末有效帧 FDE；配对比较只在参照可用子集上并报告排除数量与涉及 recording / day；聚合严格按协议第 227–229 行（窗口差值 → recording 均值 → 同日 recording 均值 → vehicle-day 等权）；手算单测含聚合（两日、一日两 recording 的不等权与等权对照）。
- 不实现训练；不读真实 H5（用小夹具）；最终冻结另批。

## P5. CL v0.78 逐窗计数工具（本地实现与测试）
- 按 v0.79.1 §6：逐场景 N = 历史窗（21 帧含锚点）内至少一帧有效的对象数 − 1（先按 `base_dataset.py` 第 600–624 行核对该定义：valid_past_mask 的构造、中心是否计入、当前帧无效者的处理；核对结果写入报告，不符则按源码为准并登记）；窗口从各批 `expected_set.json` 的 S 取（第 6、7 批待 v0.76.2）；dev 两个候选总体分别枚举；L = max(N − K, 0)、A = K × L，K AutoBot 14 / Wayformer 31；输出 `window_manifest`（模板 f4f7f0f5…）并用 `seven_a_tools.py`（b895a371…）汇总。
- 本地用 6 个真实场景与小夹具测试；只读；服务器扫描另批（阶段 C 退出后）。

## 交付
`cl80_local_prep\CL80_REPORT.md`：各包文件清单与 SHA、测试结果、未决项清单（逐条标「待裁定」）、未找到项清单；交付后停。任何一包受阻不影响其他包，但须写明受阻原因；不得为通过测试放宽 v0.79.1 的任何定义。
