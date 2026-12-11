# `P_del` 历史定义与采纳状态核对

**LOCAL READ-ONLY EVIDENCE AUDIT / NOT A NEW DESIGN / 2026-10-23**

## 结论

`P_del` 不是历史上未定义。旧 Q2 已将其实现并锁为**从当前 top-K 中删除一个对象 `o`、输出 K−1 个对象**的 learned deletion policy；它有独立的 deletion 动作空间、标签和 `oracle_del`。但是当前 v1.2 只保留 `P_del` 为描述性结果，正式候选 family 为 `{S0,R_swap,H_cv,G_direct}`，所以旧 SF/WF 定义不能自动视为新 Wayformer/AutoBot 确认策略已采纳或已验证。

## 历史操作定义

- `Q2_core_lock.md:57–69`：每个删除动作只由 `(window,o)` 唯一表示；禁止读取任何候选换入对象 `i` 的特征，只保留 window-shared 与被删对象 `o` 的信息；每个 `N>K` 窗口有 K 个 deletion 动作。网络为 `LayerNorm(d)→64→32→1`，损失、3 seeds、预算选择和内部交叉验证与 `P_swap` 相同；监督标签来自预先记录的 K 个单对象删除结果。
- `implementation_v1/q2_rules.py:18`：62D 投影列固定为 `(0, 3..20, 69..95, 120..135)`。
- `implementation_v1/train_select.py:37–42`：每窗构造 `K×62` 输入；删除标签为 `g_o=J_base−J_delete(o)`，不是 swap gain，也不是 swap oracle 上界。
- `implementation_v1/make_actions.py:31–42`：对 K 个删除候选评分，沿用 `score>0` 才执行、否则 abstain 的规则；动作只保存 `o`。
- `implementation_v1/forward_eval.py:47,95,112`：执行结果为 `tuple(x for x in range(K) if x!=o)`，即 K−1 个对象；回放校验删除身份。
- `implementation_v1/timing.py:11–18,59–62`：生产式 `direct62` 只由当时可观察的历史/当前状态/描述字段构成；部署额外成本为 K 个 selector score 加选定 K−1 输出的一次目标预测器前向。训练/审计标签生成则需独立 deletion action 评估。

对应指纹：`Q2_core_lock.md` SHA256 `6fba36332c3dcc08807c0745d686f108320c820901650e5d1f2c3d489d6e200b`；`q2_rules.py` `bcef7998a2e92827c3802e7f78e05b81833d318910ef16d424adff9d375ed769`；`train_select.py` `9a20d4d2679c6135ad7b9512a81d260ba8d1a63d24c30fdb2bb33a4b379b1b7e`；`make_actions.py` `ba70c2547a9f998117d025572fadd04eecf1b394137b7c4b4ce0ed27f938ce3c`；`forward_eval.py` `5b42f3271db97a630dc87988a5baf69f95dbe9c42fbf3b572630331eaaa5ff69`；`timing.py` `c861265ccecd9ce26d2cb95f94a776414f9c7781643ae28e2d2699e36e6ff6f6`。

## 后续采纳状态

- `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_DRAFT.md:134` 与 V1:170 曾把 `P_del` 作为“同信息条件 learned deletion contrast”保留；文件分别为草案和早期正式版，SHA256 `9521173488450a0e3957679a74119a4d813e408c6b853300288c217ffd823553`、`884d89a8101213c8174cf2de335b8645af9abb5502247112bc0fdfe0e2e57bb3`。
- V1.1:194、V1.2:194 将 `P_del` 与 larger-K 降为描述性；V1.2:196 的确认候选 family 不含 `P_del`。V1.1 SHA256 `c7059e30319ccb0a6aabc62ccb16b1a46d064ed74d0372461feb0d007dd01ed1`；V1.2 `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`。

因此应在当前矩阵中记录历史定义与成本，但状态只能是“旧 Q2 已实现、v1.2 描述性、新模型链未移植/未验证”。`oracle_del` 必须保持为独立 deletion 上界，不得用局部或 full-outside swap oracle 代替。

检索范围：冻结协议目录中的 V1_DRAFT/V1/V1.1/V1.2 与审阅材料；本机 `q2_supplement_v2/v3` 的 Markdown、JSON 与源码；已归档 headroom 研究设计和 task-2 根级 Q2 证据。未连接服务器，未读取 confirmation/sealed 数据。
