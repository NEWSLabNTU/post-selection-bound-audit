# EVIDENCE INDEX AND OPEN GAPS — 2026-10-23

**状态：本地只读证据盘点；非协议修订、非执行授权。** 本轮未连接服务器、未运行模型/吞吐基准、未读取 DB 或 confirmation 收益。

## 1. Gate C / anchor 规则

当前可定位的 Gate C 正式来源不是单独的“Gate C 草稿”，而是冻结步长勘误 `TRAINING_STRIDE_AND_BUDGET_ERRATUM_V1_FROZEN_2026-10-22.md`（SHA256 `138a626edde77f2e6b03b4142a4855f3bc0d0f9b933e533defe25640e98b44af`）与父协议 `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`（SHA256 `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`）。

| 项目 | 状态 | 精确证据 |
|---|---|---|
| recording 原始时间轴相位 | 已定义 | 勘误 29–44：候选步长 `{2,4,6,8,10,12,16,20}` 秒，2 秒只是最细候选，不是预选最终值；以 Unix epoch `0` 为固定相位，从 recording 原始时间包络生成完整 nominal grid，再做覆盖/缺失/来源资格判断。父协议 47 同样规定 `t=j*stride_us`。|
| 2 s / 15 s | 已定义但含义不同 | 勘误 23–25：训练固定 2 秒规则被候选步长族替代；dev/confirmation 15 秒不变。父协议 65–66：dev/confirmation 15 秒，且每 recording 至多 20 个去重评估 anchor。|
| timestamp 映射 | 已定义 | 勘误 46–64：映射 `E(recording_id, nominal_timestamp_us; source_hash, config_hash)` 必须无状态且与 stride 无关；在半个原生采样间隔内取最近 observation，等距取更早；不得跨 gap、DB shard、scenario；保留 nominal→actual alias。父协议 47 给出同一规则。|
| 多 scenario 同 anchor 去重 | 已定义 | 父协议 49：物理身份 `(recording_id, actual_anchor_timestamp_us)`；同一物理窗口跨 DB/scenario 只计一次；内容/时间一致时按 source path UTF-8、再 scene ID 取首；冲突即停。勘误 54–60 重申物理身份、canonical source 与遍历/stride 无关。|
| 未覆盖 anchor | 已定义 | 父协议 75：普通边界缺帧为不合格 anchor；字段缺失、系统不兼容或预期数据无解释缺失必须暂停并保留原因，不得整批丢弃或替换。勘误 35–44：必须保存每个被拒 grid point 的理由。|
| Cap500 | 已定义 | 父协议 58；勘误 66–89：先得到去重且合格的 vehicle-day 列表，再按 `(actual_anchor_timestamp_us, recording_id UTF-8, anchor_id UTF-8)` 排序，用冻结整数索引公式选最多 500。不得从已 Cap500 的 2 秒集合派生其他 stride。|
| Gate C 扫描 | 已定义 | 勘误 143–149：ScenarioNet 全部通过后扫描 564 train + 146 dev recordings；不做正式 H5/模型 forward；训练对所有 stride 候选给 exact Cap500；dev 固定 15 秒且每 recording max20；按冻结 non-forward target eligibility 统计每 recording/model 精确 target 数；若精确 target identity 必须依赖 H5/GPU 则停止并修订。|
| `[-2,+6]` 与 `[-2,+3]` 完整监督覆盖窗 | **本范围未锁定** | 父协议 45 明确 history/future lengths、sample rate 等仍须由正式转换配置核验冻结，mini 观察到的 `past_len=21/future_len=60` 不能当锁定值。父协议 67 只锁定评估计分帧 `+0.1…+3.0`（30×10 Hz），不等于明确锁定源覆盖窗 `[-2,+3]`。在上述正式文件中未找到 `[-2,+6]` 或 `[-2,+3]` 条款，不能补编。|

## 2. signed-response 与 `G_direct`

来源：父协议 194–198、235–249、267–269；`STAT_INFERENCE_REGISTRATION_V1.md`（SHA256 `a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca`）95–100。

- **已正式定义的边界**：候选族为 `{S0,R_swap,H_cv,G_direct}`，signed-response 与 direct scalar gain predictor 必须并存；所有策略只能在 `A_all + abstain` 内行动。开发集按 vehicle-day grouped 5-fold；辅助网络、normalizer、feature selection、calibration、threshold 都必须 fold 内隔离。最终 B 线用已锁定超参数/训练步数/特征/弃权规则在 40 天、146 recordings 上拟合，再进入 confirmation。三 seed 为 `20261006/07/08`，各自评估后平均 loss，禁止动作集成或挑最佳 seed。
- **允许输入**（父协议 247）：决策时可获得的 history/map/agent type-validity/S0 rank，以及无需 target-predictor forward 即可取得的冻结辅助特征；禁止 future、真实误差、oracle action、其他窗口标签。每窗口 target predictor 正式 forward 恰好一次（249）。
- **未锁定/未找到正式定义**：signed-response 与 `G_direct` 的逐维特征表、训练标签/目标的精确公式、模型结构、损失函数、normalizer 数值规则、具体弃权判据/阈值、开发调参搜索空间、优化器/训练步数/checkpoint 选择规则。现文只要求这些在 confirmation 前锁定，不能把名称扩写成实现。

## 3. 读吞吐实测

`D:\RTX5090\S2B_logs\S2B_MINI_PIPELINE_2026-10-17.md`（SHA256 `06bb09dfb3c952f27b6033faf9108a40b0e6645183b321c40f93db92468d7772`）416–449 是实际无模型读取测量：Wayformer train cache 16 H5、46,936,663,479 bytes，batch 128，前 50 batches；cold 约 8.95–9.96 s/batch、约 35–36.6 MB/s，hot 单 worker 约 0.227–0.236 s/batch，机械盘利用率约 88–89%，4 workers 未改善总时长。

但同报告 426 明记测量期间下载 `.part` 仍增长约 2.2–2.9 GB。因此这是“有实际读吞吐证据”，**不是下载结束后的独立测量**。在本次限定搜索范围内未找到另一次已确认 post-download benchmark；本轮按要求没有补跑。

## 4. larger-K 与本地 UniTraj 静态证据

- 父协议 251–257 已登记 larger-K 候选 `{K+4,K+8,K+16,2K}`，仅限模型无需改代码即可接受的值；选择不超过 signed-response median latency 110% 的最大值，并在 confirmation 前冻结。
- 在本次限定本地报告搜索中，未定位到 2026-10-16 “改 K 推理压力测试”的可核验结果文件，故无法证明历史结果与现登记冲突或兼容。
- 本地 vendored Wayformer：`wayformer.py` SHA256 `3946d8af8fe0c62db21408b8c09777f84224d0925993d3cd80df8653df0789d7`。行 33 把 `_M=config['max_num_agents']`；64–67 创建形状 `(1,1,_M+1,d_k)` 的 `agents_positional_embedding`；125–131 用运行时 `num_agents=agents_in.shape[2]+1` 切片 `:num_agents` 后与 agent tensor 相加。对应 `wayformer.yaml` 行 34 为 `max_num_agents: 32`（SHA256 `58202bc8c44efb6156d406ea4cc85ed56bfe86e04e502bd7d5f2ec6350b696dc`）。静态上，输入 agent 维不得超过该位置嵌入容量；“哪些 K 无需代码改动、checkpoint 是否匹配、实际延迟”仍需对部署版本/配置做受控核对，本地源码本身不能证明。

## 5. 机制分解与声称的实证数字

父协议 214–221 的现定义是先固定原 query slot 做几何项，再做 slot 切换：

`R_geom = J(y0[m0]) - J(ya[m0])`；`R_switch = J(ya[m0]) - J(ya[m1])`；`D=R_geom+R_switch`。

协议同时警告这是“固定 query-slot 对应下的算术分解”，不能自动推出纯几何/纯模态切换的因果解释。因此，若旧轮采用“先切换、后几何”，它与当前分解的中间项不是同一 estimand，必须另列，不能直接并表。

本次对已知 outputs 与 `q2_supplement_v3` 的限定文本搜索，没有找到可核验的“24/457 windows”或“19% 收益”结果记录；只找到协议/研究日志对分解公式的描述。故这两个数字当前应标为**来源未核实**，不能作为已完成实证。若其来源只在服务器运行产物中，应由主执行线程按文件路径、hash、分母定义和计算脚本另行核验。

## 最小开放缺口

1. 正式转换配置尚需锁定 history/future/source coverage，不能把 `[-2,+6]`、`[-2,+3]` 当已冻结事实。
2. signed-response / `G_direct` 目前只有研究边界和拟合纪律，没有足够可执行的模型、目标、特征与弃权定义。
3. 没有找到下载结束后的读吞吐测量，也没有找到本地可核验的 10/16 K 压测或“24/457、19%”实证文件。

