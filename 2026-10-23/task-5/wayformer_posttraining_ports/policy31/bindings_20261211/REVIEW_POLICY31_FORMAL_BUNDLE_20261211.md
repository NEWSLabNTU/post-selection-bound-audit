# Wayformer nuPlan 31 槽正式候选包：审阅索引
Tier 1 - 本件交付候选配置与合成演练证据；若证据绑定错误，复核原 SHA 后再交审。
Action: none

**请审核，未放行。** 241 GPU1 仍按 MTR WOMD 08 完训、AutoBot WOMD 多对象前向结束并释放的顺序。此包没有正式批准文件，没有登记真实访问、打开真实打分值或占用 GPU。[C01][C02][C05][C08]

## 审阅文件（与本索引同目录）

| 件 | 文件 | SHA-256 |
|---|---|---|
| 共用入口 | bound_launch.py | `bbf006e84f15660d0350b5db791dabbac737026bde9d4aadfa3754e84367e91c` [C01] |
| 正式候选配置，含三颗转换与三个拟合模式的共同配置 | FORMAL_PROFILE_CANDIDATE.json | `d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0` [C02] |
| 正式拟合前输入绑定 | WAYFORMER_NUPLAN_POLICY31_PREFIT_BINDINGS_20261211.md | `57463e084999cf00524178e6701c3d34ed729f3b91f4b51392a17546f442631b` [C03] |
| 访问记录条目草稿 | DEV_ACCESS_ENTRIES_POLICY31_DRAFT_20261211_r2.md | `9fead12ccf58d8f142f5cf9c316a43ebf45d451d98fe7fe13cf926e8cc6c3f0d` [C04] |
| 验收计划（预跑版） | ACCEPTANCE_PLAN_POLICY31_BUNDLE_20261211_r2.md | `c5cc036dc1356800d06d73eacc8d458257b6b5d47072f3b88e807fbfc18be41b` [C05] |
| 241 演练程序包逐文件摘要 | REHEARSAL_RUNTIME_SHA256.txt | `eda369d06f6fe42b406b055090fc32d55f90a1c6983a2fedc8d881a45470cd2d` [C06] |
| 仅合成 CPU 演练的部署与调用脚本 | stage_and_run_wf31_rehearsal_241.sh | `81a8dde033f3317c5ec3d36bc5c9e340a09bc41b18a0f63aa197f4ed02e7f499` [C07] |

转换、拟合用同一 `policy31.bindings_20261211.bound_launch` 入口，分别用 convert 和 fit 阶段；正式档配置候选和合成档分开。三颗转换各自有 projection 和 slice 目录；拟合的 own、additive、loso_mean 各有独立 base，两个变体另有各自的 diagnostic。正式配置尚无负责人批准或真实解锁，真实访问须先按草稿登记。[C01][C02][C04][C07]

## 241 单次合成 CPU 演练：通过

记录 #6787 返回码 0，达到转换、组装和三个模式的报告，最后写出合成完成标记。预跑验收计划、程序包与入口均在同一次有效记录里核对。合成减小了拟合预算、样本数及批量，使用 CPU，不证明正式数据吞吐、GPU 容量或正式运行获准。[C05][C06][C07][C08][C09]

| 项 | 实际符合 | 实际单点违反 |
|---|---|---|
| 31 槽行 | 10 个可替换窗，310 删除行、620 替换行，通过形状及顺序核对。 | 改一个窗的行计数，检查拒绝。 |
| Δ | own、V-add、V-loso 三种实际配置均记录数值 2.4881979157507845 mm。 | 改为舍入值 2.488，检查拒绝。 |
| 共用文件 | 每个变体各六份与 own 逐字节相同，共 12 次比较。 | 改一个合成动作 CSV 字节，检查拒绝。 |

原始回执见 C08–C09；241 合成输出路径与转换、比较回执的完整摘要见 C10–C11。核验只据原始日志和本机摘要，没有另开连接重复执行。[C08][C09][C10][C11]

```claims
C01 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/bound_launch.py | bbf006e84f15660d0350b5db791dabbac737026bde9d4aadfa3754e84367e91c
C02 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/FORMAL_PROFILE_CANDIDATE.json | d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0
C03 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/WAYFORMER_NUPLAN_POLICY31_PREFIT_BINDINGS_20261211.md | 57463e084999cf00524178e6701c3d34ed729f3b91f4b51392a17546f442631b
C04 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/DEV_ACCESS_ENTRIES_POLICY31_DRAFT_20261211_r2.md | 9fead12ccf58d8f142f5cf9c316a43ebf45d451d98fe7fe13cf926e8cc6c3f0d
C05 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/ACCEPTANCE_PLAN_POLICY31_BUNDLE_20261211_r2.md | c5cc036dc1356800d06d73eacc8d458257b6b5d47072f3b88e807fbfc18be41b
C06 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/REHEARSAL_RUNTIME_SHA256.txt | eda369d06f6fe42b406b055090fc32d55f90a1c6983a2fedc8d881a45470cd2d
C07 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/stage_and_run_wf31_rehearsal_241.sh | 81a8dde033f3317c5ec3d36bc5c9e340a09bc41b18a0f63aa197f4ed02e7f499
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6787_10.4.42.241/stdout.txt | e5fd633d5f60d588fdb40041815e879e18b610a4483705d0ae77d6ddd0e24bcd
C09 | line | cl131_post_seed2_tools/phase_b/ssh_log/6787_10.4.42.241/stdout.txt | 57 | contains "WF31_SYNTHETIC_241_COMPLETE"
C10 | line | cl131_post_seed2_tools/phase_b/ssh_log/6787_10.4.42.241/stdout.txt | 54 | contains "0a6dfd0f8514e2496d2a684b7f05c9b304bb3d8a3ce263916840703d2d5752f5"
C11 | line | cl131_post_seed2_tools/phase_b/ssh_log/6787_10.4.42.241/stdout.txt | 55 | contains "a39729a97adf29951acbe3f457bd2c7d7c25d57c74630d0b57904e44de3ea430"
```
