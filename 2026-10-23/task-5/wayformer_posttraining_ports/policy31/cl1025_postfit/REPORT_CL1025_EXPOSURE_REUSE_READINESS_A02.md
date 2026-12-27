# CL1025 第 3 节：暴露普查的开发侧复用核查

Tier 1
Action: read-only

## 判定

| 检查 | 本轮结果 | 原因 |
|---|---|---|
| E-1，三个正式训练运行的录制集合与 AutoBot m0 | 未核成，不等于已发现不一致 | AutoBot 的 564 段是其 m0 与其训练池的内部核对，不能验 Wayformer。Wayformer 的实际入口绑定 f20；本机现有启动及冻结记录能定位源，但不足以拿到三份实际运行与完整成员到录制 ID 的绑定，不能逐项做集合差。[C01][C02][C03][C04] |
| E-2，Wayformer 全部开发窗与普查开发窗 | 未核成，不等于已发现不一致 | 两方都报 2,915，仍须比较规范键 (recording_id, actual_anchor_timestamp_us, ego)，不能拿哈希形状或计数替代。Wayformer 可用 241 已绑定无标签缓存 INDEX.json 中逐窗原始 key；AutoBot 的对照程序用 Task B 实际锚点、Task D C-bound 清单和 CL75 scene manifest 交叉核对，当前授权目录内只取得代码与计数回执，没有逐键集合文本。[C01][C02][C05][C06] |
| E-3，按摘要沿用 | 不沿用、不重跑 | E-1 和 E-2 尚未完成，不能据计数宣称等价。[C01][C02] |

### 需要补的最小材料

- E-1：请提供已绑定的每颗实际训练录制 ID 文本，或补准只读 142 的下列确切训练控制文件（先核配置、运行 lineage 与 f20 摘要，再取成员到 recording 的映射）。f20 行本身只有 root_id/record_key，不是 recording_id；不读训练样本数组。AutoBot 侧仍需只读 m0 已封清单，或准从其绑定的 P1/P2 结果、每根 scene manifest、P1 TSV、train_pool_v2_recordings.csv 原样重建其录制 ID 集合。[C01][C03][C05]
- E-2：需要 AutoBot 开发侧 2,915 个规范键的只读导出（或准读其三个登记 manifest）；Wayformer 从 241 已绑定 CACHE INDEX 提取同 3 元组。两组先证各 2,915 条且无重复，再逐项比；反例 E-1 换一个真实格式的录制键，E-2 去掉一个窗口，均须产生非空差集。未启动比较，不报通过。[C01][C02][C05][C06]

```text
142（本轮未开；请求只读）
/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261006-v1.json
/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261007-v1.json
/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json
/tmp3/thsxw_wf/formal_v3_2/daemon_state.json
/tmp3/thsxw_wf/train/formal-s20261006-v1/RUN_LINEAGE.jsonl
/tmp3/thsxw_wf/train/formal-s20261007-v1/RUN_LINEAGE.jsonl
/tmp3/thsxw_wf/train/formal-s20261008-v1/RUN_LINEAGE.jsonl
/tmp3/thsxw_wf/formal_v3_2/frozen/FREEZE_RECORD_f20.json
/tmp3/thsxw_wf/formal_v3_2/frozen/frozen_h_manifest_f20.jsonl
/tmp3/thsxw_wf/formal_v3_2/frozen/frozen_roots_f20.json
/tmp3/thsxw_wf/formal_v3_2/frozen/train_roots_f20.json
```

## 未来留出普查的无标签依赖（不是现有可读路径）

1. Wayformer 自己签署的 7b 批准件及输入、程序摘要。在批准之后，本线的受保护构建才产出窗口属性表（window_id、recording_id、vehicle_day、city；规范锚点为 recording|integer_timestamp_us|ego）、录制登记（recording/day/city/split），以及 Task B 实际锚点 token、相对成员路径。
2. Task D 的 C-bound 部分将实际锚点、时间戳、成员路径、start_token、map_version 和转换场景身份绑定到同一规范键；副本核转换场景存在性、全域键及分区、重复项与 DB 根。在登记的 nuPlan SDK 下，从原始 DB 仅查历史锚点的 lidar 时戳、自车 x/y、有效性与地图版本，用于两个空间距离 × 时间容差的匹配。城市和训练成员来自已登记名单。AutoBot 路径只属范例，不作为 Wayformer 留出输入。[C05]
3. 输出先记两套历史命中键、覆盖／未知、四个车日标志和实现摘要，随后才能纳入 Wayformer 已登记的后续封存与唯一接标签顺序。归属未知时保留未知，不把它记成未命中。[C01][C05]

## 前提与操作记录

[C02] 的开发对照与 m0 计数、[C03][C04] 的正式运行绑定、[C05][C06] 的窗口身份来源是上述结论的前提。尚缺的文件列在上方，未对 142 做存在性查询。操作限既有本机派发、代码和无标签元数据；未远连、未列留出、未修改、未删除。只新增本报告。首轮只读核查到此，不在不同或尚未比对的名单上复用。[C01]

```claims
C01 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C02 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | 74 | contains "P1 索引 m0 的录制 564 个"
C03 | sha | T5\cl471_wayformer_training\remote\formal_daemon_v3_2.py | 07ed3b73cab807b3278c335d6d7e6cc467b44ac19bd271086a19b91dd1dd1053
C04 | line | T5\cl471_wayformer_training\remote\formal_daemon_v3_2.py | 151 | contains "frozen_tag=f20"
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\ho7b_db_anchor_census.py | e951c6d7275befed28f0ac5007d6760c2ed7a7d46c69ab80010dba29cd6b6cfb
C06 | sha | T5\wayformer_posttraining_ports\policy31\features_v1.py | c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3
```
