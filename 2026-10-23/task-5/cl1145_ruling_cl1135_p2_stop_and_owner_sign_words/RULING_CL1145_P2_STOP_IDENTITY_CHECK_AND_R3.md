# 裁定 CL1145：预检 b 的 P-2 停报成立；准两件，另加一项身份核对（本件不开标签）

Tier 1 - 判错的代价：把“选错了场景”当成全部原因，放过缓存内窗口在正式扫描里中断的可能，那一次访问就白用；恢复途径：本件全部不用标签、可重做 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-14 00:21，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 P-2 停报的会话（AutoBot 多对象 WOMD 执行）[C01]。本件是派发 CL1135 与补充 01 之后的裁定 [C02][C03]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C04]

转发即可执行 [N01]。**本件不批准：** 打开 WOMD 评估标签；以正式模式启动标签进程；往总日志写正式的行；改冻结包 v4 [N01]。

## 0 我的判断

- **停得对。** 你没有自己改了选取再跑，这一点是对的 [C01]。
- **这次失败不是检查过严，也不是复审说的那个毛病。** 失败的那个训练场景，只含历史的转换同样失败 [C05][C06]。评估集清点时排除的 9 个窗口报的是同一个函数、同一行 [C07]。正式扫描只对进了缓存的窗口走原生分支 [C08]，所以这一类场景在正式扫描里不会被送进去。你的选集比正式扫描的对象多了这一类，这是选集的问题 [N01]。
- **但你提的那一点是真问题，要先答。** 缓存是用只含历史的场景清出来的，正式扫描喂的是完整场景。若报错与第 20 帧之后的状态有关，缓存内的窗口也可能中断 [C01]。200 个场景里两种转换结果一致，只说明没看到 [C05]。
- **答它最强的证据不是读源码，是 12-06 的登记读取。** 交付里说同一段代码、同一个环境在那次读取里跑通过 [C09]。那次喂的就是完整的评估场景。如果这次正式配置的缓存、待扫名单、源码、环境与那次逐项相同，那么这次会走原生分支的每一个场景，都已经用完整场景走通过一次；这段处理没有随机性的话，结论就定了。所以加一项身份核对（下表 Q-2）[N01]。

## 1 性质

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C10] |
|---|---|---|---|
| Q-1 | 预检 b 第三版：选训练场景时先做只含历史的转换，转换失败的不选，逐个记下是哪几个、报什么错。其余照补充 01 的 P-2，判据不变 [C03] | P-2 验的是正式扫描会走原生分支的那一类场景 [C08] | 把一个只含历史转换失败的场景强行放回选集，扫描照旧停住；现成的例子就是这次的输出 [C06] |
| Q-2 | 身份核对（只读）：这次的正式配置与 12-06 登记读取所绑定的配置 [C11]，在六样上路径与摘要逐项相同：缓存及其索引、待扫名单、UniTraj 源码树、Stage0 代码、解释器环境、读取程序包。并从登记读取自己留下的记录里读出：当时走原生分支的场景数、有没有一次中断 [N01] | 缓存内的窗口用完整场景做原生预处理不会中断 [N01] | 把六样里任一样的摘要改一位，比较报不同 [N01] |
| Q-3 | 读源码（只读）：`datasets/common_utils.py` 与 `datasets/base_dataset.py`。写明报错那个函数的输入来自哪些量，含不含第 20 帧之后的状态，各给行号；并写明这段处理里有没有随机数 [N01] | 同 Q-2 [N01] | 读的文件与 241 上正式配置指向的那一份摘要不同，结论不采信 [N01] |

说明 [N01]：

- **次序：** Q-2 与 Q-3 先做，都不占卡；再跑第三版。
- **Q-2 有一样不同就停下报告**，写明是哪一样、两边各是什么。不要自己判断“不影响”。
- **Q-3 从代码判不了就照实写判不了。** 这时以 Q-2 为准。
- **Q-2 相同、Q-3 判为与未来帧无关、第三版通过：** 这一条残余就关了。三样里缺一样，我带着残余去问负责人，不默认放过。
- **起跑、放行、总日志脚本**照补充 01 的新表改 [C03]；你报告里按旧表通过的演练，满足新表的照留。

## 2 访问范围补两处

- 你用的训练场景目录不在 CL1135 的访问块里；我当时写了“先查现成的”，没有给路径 [C02]。现在补上，只读 [C12]。
- 两个源码文件在补充 01 放开的 UniTraj 源码树里；本件明确准你直接读这两个文件 [C03][C13]。

**停下来报的**照 CL1135 [C02]，另加：Q-2 有不同；第三版不过。

## 3 我读了什么，没读什么

- 读了：停报正文全文；`diag_p2.log`、`J_EXCLUDED_02.txt`、`pre_b_r2.log` 第 18 到 27 行、`K_CALLER_01.txt` 的原文 [C01][C05][C07]。
- 没读：你的四份脚本和预检脚本。批准起跑脚本之前我会逐行读；本件不批准它们 [N01]。
- 没核：12-06 登记读取的记录里有没有“走原生分支的场景数”这样一个现成的数；没有的话，报能读到的最接近的量 [N01]。

```access
READ   | pc  | T5\cl1145_ruling_cl1135_p2_stop_and_owner_sign_words
READ   | pc  | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135
READ   | pc  | T5\cl1005_multi_object_autobot_dev
WRITE  | pc  | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/cl131/cl1005_multiobj/womd/cl1135
READ   | 241 | /mnt/evo/thsxw/womd_train/converted_v2
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20
READ   | 241 | /home/thsxw/cl131/cl196_womd_stage0
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache
READ   | 241 | /mnt/evo/thsxw/cl436_a_dev35_02/inputs
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
```

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1135_PRELAUNCH_STOP_P2.md | 3ad01902c22bea02ef4c3dbe1e5175a0949ca1877fdca5f0f5e5901365f9794e
C02 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.md | a75232e077f145882df992e18ed9723b20666cf1511016b85d9197dd3ad23ff8
C03 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SUPP01_CL1135_PROPERTIES_REPLACED_AFTER_REVIEW.md | 4fb641473f769046138b72b8c292f45c6a4f11ff1ebeecaa2e81a2b23c781ac4
C04 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\diag_p2.log | 5 | contains "1 history only IndexError: index 0 is out of bounds for axis 0 with size 0"
C06 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\fetched\diag_p2.log | 6 | contains "('00020', 53, 'stops', 'fails'"
C07 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\records\J_EXCLUDED_02.txt | 3 | contains "find_true_segments"
C08 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 308 | contains "if row.get('cached') and valid.all():"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 163 | contains "同一段代码、同一个 Python 环境在 12-06 的登记读取里跑通过"
C10 | plan | CL1145.Q-1:Q-3
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 212 | contains "/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/config.json"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1135_PRELAUNCH_STOP_P2.md | 102 | contains "/mnt/evo/thsxw/womd_train/converted_v2"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 54 | contains "UniTraj_dea7c744_worker_patch"
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```