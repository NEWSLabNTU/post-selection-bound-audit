# CL826 把关读取范围收窄补记 01

级别 1 — 错把数值重算当身份核验会给后续放行错误依据；本件补正说明，不重跑已发布读数。
Action: none
写于 2026-12-01 16:34。使用 research-core [C40]、CL635 纪律 v4 [C01]、提交检查 v5。输入为原把关、绑定代码及已发布重算；输出为本新件；下游为裁定与放行前提；无服务器花费。

原把关第 46 行“它们不进入读数，读数已由我独立重算覆盖”说得过宽，撤回该解释；原文件和原回执保留。[C80][N01]

| 项目 | 来源 file:line | 结果 |
|---|---|---|
| 名册、块和缓存 | run_02/cl826_bound.py:64–101 [C64][C91][C24] | 确定输入身份与有效支持，会影响读数。不能用输出的日表重算替代这些检查。[N01] |
| 模式、导入、分片和调用 | run_02/cl826_score_train_r2.py:231–296 [C65][C21] | 参数/生产入口控制读什么、如何产出与何时调用报告，属于读数链。本轮已全文检查这两份代码。[N01] |
| 独立重算的实际能力 | gate_recompute/recompute_cl826_d5.py:26–72 [C27][C88] | 独立重建日表和点值，区间复用同一 band；只对回逐窗 J/H，Hdel 没有独立追到远端 actions。数值一致不能证明源身份或完整部署链。[N01] |
| 收尾封包工具 | 原把关:46；CODE_REVIEW:71 [C80][C37] | 本补记不认证未审计的封包工具。它们按角色关闭，本件不执行封包、改动原件或声称历史部署已重新验证。[N01] |

收窄后的正确表述：在所绑定训练产物与原身份凭据的范围，重聚合支持既有数值与 FAIL；原运行身份、名册、来源和部署仍分别由对应审计证据支撑。本轮静态检查补上 bound 和评分入口的阅读，不能追溯改变原先“读过什么”的历史。[C35][C21][C24][C30][N01]

判读不变：e_Y(J) 为负，FAIL 照记；本件不将 FAIL 改成 PASS，不提出新的正对照或测 m，不批准任何 dev 解锁。[C30][C03][N01]

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
C21 | sha | T5\cl826_cl417_pc_train_scoring\run_02\cl826_score_train_r2.py | f49c0f9882a88958cc208716b02de469215782c972e87fe4a4183f5da7b1ace5
C24 | sha | T5\cl826_cl417_pc_train_scoring\run_02\cl826_bound.py | 6f8a12846128126c8d524462da394fb0a5887c7d010b4019a2cd333bf1305c11
C27 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute_cl826_d5.py | 031be83525aea24738d8fe7854a85ea7750041790d7ceba6a826c0426992e55c
C30 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute.stdout.txt | d6e806908485c4296534c40181fb8d7c92c603cc43118dd7072c89932f23cdb7
C35 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C37 | sha | T5\cl844_cl417_design_amendment_01\codex\CODE_REVIEW_CL844_CODEX.md | 365f1f9e55ac113828b5f2d5d5c4a8fab2e3f4c20b2e2dcf3591f1b5199b9ec5
C40 | sha | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C64 | line | T5\cl826_cl417_pc_train_scoring\run_02\cl826_bound.py | 80 | contains "for row in rows:"
C65 | line | T5\cl826_cl417_pc_train_scoring\run_02\cl826_score_train_r2.py | 282 | contains "if args.mode == "preflight":"
C80 | line | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 46 | contains "- 未读：评分脚本 r2 的 `report_arms` 之外的参数解析段；`cl826_bound.py`；`seal_cl826_delivery.py` 等收尾工具。它们不进入读数，读数已由我独立重算覆盖。"
C88 | line | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute_cl826_d5.py | 43 | contains "p = per[r["window_id"]]"
C91 | line | T5\cl826_cl417_pc_train_scoring\run_02\cl826_bound.py | 97 | contains "need(common.sha256_json(header) == CACHE_SEMANTIC and header["split"] == "train" and"
N01 | nocode | Independent scientific judgement, proposed requirements and explicitly conditional approval advice; not claims of implemented or deployed behaviour.
```
