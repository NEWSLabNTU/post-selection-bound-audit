# Wayformer nuPlan 31 槽开发集访问记录条目草稿
Tier 1 - 日志如果记录错，会把派发候选误认成真实访问；当前仅草稿，尚未占用任何日志编号。
Action: none

**未登记、未放行、未访问。** 负责人正式放行后，先在共用开发集访问记录按当时实际下一编号登记相应条目，再向进程提供打开已绑定输入所需的访问凭据；不沿用旧 CL231 的编号或批准，不预填时间。当前合成 CPU 演练不记为真实开发集访问。[C01][C02][C03]

共同绑定：Wayformer nuPlan 独立登记的确切摘要见 C01；CL224 变体机制补充见 C02；本线已接受的输入绑定见 C04。写入实际条目时，将完整登记 SHA、真实候选脚本 SHA（非合成替身）、其配置 SHA，以及负责人放行文件与自身摘要一并写入。[C01][C02][C04][C06]

共用转换与拟合启动脚本 SHA-256：`bbf006e84f15660d0350b5db791dabbac737026bde9d4aadfa3754e84367e91c` [C06]；待核的正式配置 SHA-256：`d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0` [C07]。每条在实际日志中另填自己的运行阶段、模式与放行物，合成配置不能替代。预留证据用共用日志路径、实际新增记录的字节偏移／长度与摘要对照；不伪造编号、签字或实际记录。[C06][C07]

| 待登记条目（非实际编号） | 目的及允许开启的唯一范围 | 必须加在相应记录里的运行身份 |
|---|---|---|
| 转换 06 | 20261006 已承诺的开发打分主表，转为 31 槽训练切片 | 06 的 ACTIONS/WINDOWS/RECEIPT 绑定，同一已验收 DEV 特征/折，独立 06 切片路径 |
| 转换 07 | 20261007 已承诺的开发打分主表，转为 31 槽训练切片 | 07 同口径三摘要和独立 07 切片路径 |
| 转换 08 | 20261008 已承诺的开发打分主表，转为 31 槽训练切片 | 08 同口径三摘要和独立 08 切片路径 |
| own | 正式开发集 P5/P6 五折嵌套 OOF 与登记主报告，只读取批准的三片组装后的开发标签表 | 三片表头 SHA、组装表头 SHA、精确解锁文件 SHA、own 配置和输出目录 |
| V-add | 加性训练标签诊断；真实评估仍用本系统原标签 | 同一组装/解锁身份；additive 配置、重建主输出与独立诊断目录 |
| V-loso | 另两颗均值训练标签诊断；真实评估仍用本系统原标签 | 同一组装/解锁身份；loso_mean 配置、重建主输出与独立诊断目录 |
| 第一次查看收益 | 只记录实际首次查看开发策略收益的时间与人员；不先填，不替代上述读取 | 获准查看对象与实际报告摘要，不把程序生成文件的时间记成查看时间 |

登记模板字段：`number`、`event=reserved_before_open`、真实时刻、运行身份、`split=dev`、`purpose`、`registration_sha256`、`script_sha256`、`profile_sha256`、`release_sha256`、明确的输入摘要和写入目录。完毕后同条追加闭合状态、实际完成与回执摘要；失败只记录当次结果，不将失败当作下次开读的放行。转换的三条须覆盖最初一次打开每份 ACTIONS 和 WINDOWS，不能在转换后补记。拟合三条须覆盖读取已转换表；这不等于再次打开原始数据。任何读真值 H5、确认集或留出集都不在此范围内。[C01][C02][C03][C04][C06]

```claims
C01 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C02 | sha | cl224_policy_label_variants/FREEZE_RECORD_v1_2.md | 3d809ffc4090c783d286313cb9997bf626821af1ddd820c1936dc73ce95c0577
C03 | sha | cl231_policy_stage_real_run/PROMPT_CL231_policy_stage_real_run.md | 2778cfc714ea0ff9780bb4bb3d6510f85784345b896f5407c9a6034cce8bd016
C04 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/WAYFORMER_NUPLAN_POLICY31_PREFIT_BINDINGS_20261211.md | 57463e084999cf00524178e6701c3d34ed729f3b91f4b51392a17546f442631b
C06 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/bound_launch.py | bbf006e84f15660d0350b5db791dabbac737026bde9d4aadfa3754e84367e91c
C07 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/FORMAL_PROFILE_CANDIDATE.json | d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0
```
