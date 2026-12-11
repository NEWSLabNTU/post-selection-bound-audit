# CL770 修订 01 本机实现与合成验收交付

Tier 1 - This local implementation is reproducible before approved real evaluation. A mistaken gate can be corrected from the retained synthetic evidence.
Action: run
Written 2026-12-01 18:21

**结论 PASS，本派发的 P1–P11 本机实现和合成验收已交齐。** 最终验收包含 142 项统计与终局检查、484 项入口检查，以及两臂各五窗的实际评分/store/转换演练，三个子进程均为 0，stderr 为空。[C04][C05][C06][C28]

当前候选按已确认的 S3 与修订 r5 绑定。源码、依赖和输入在 [IMPLEMENTATION_LOCK_r2.json](IMPLEMENTATION_LOCK_r2.json) 中，新增源码差异在 [IMPLEMENTATION_r2.diff](IMPLEMENTATION_r2.diff)。较早本机版本、首轮回执和子任务的首轮证据随包保留。38 个已列上游源文件在收尾核对中均为 MATCH。[C01][C02][C03][C09][C10][C22]

| 性质 | 实际接入 | 本机验收依据 |
| --- | --- | --- |
| P1 六步触发 | 三指标可用性、J 优先、严格排零及未舍入 Δ。独立 oracle 对照 375 组指标/门状态组合，另核等号与 ULP。 | 入口检查。[C05] |
| P2 真门与回执 | 两臂身份→F3→评分→T6→同臂对账→seal。核生产者时间、用途、输入、实现、NumPy 和数值约定，以及被引用原件字节。 | 错臂、缺件、改 SHA、seal 失败、源环境改变均挡决定。[C05][C17] |
| P3 公开边界 | 有效 seal 之后发布一个追加位。触发原因与科学异常留在受限输出内。 | 宽带和排零追加的公开输出相同；异常子进程的数值 stdout 与 traceback 保存在内部。[C05][C18] |
| P4 四支持 SE | 原首对、共同支持首对、第二对、逐日合并各按 Q 算有效车号刀切 SE。 | 手算 oracle、名册无贡献车号、空块留一、少于五日仍有点值。[C04][C19] |
| P5 有序终局 | 逐 Q 消费等待、已确定不可用、合并宽/无带和严格同向条件。 | 三个 Q 的等号、零、异号、缺失及等待边界。[C04][C20] |
| P6 权威身份 | 四系统逐窗与同一权威录制/车日表核对。 | 第二对两臂一起重映射录制，计数相同仍被拒绝；合并保留共同日数。[C04] |
| P7 B3/B4 | 三个旧系统的已存切片核对先于新访问。新臂独立身份转换并逐项消费 J/H/Hdel 对账统计。 | 原 CL169 与 CL173 数值代码在合成数据上接通。错键、错序、超差和结构零错误被拒绝。[C05][C06][C14][C24][C25] |
| P8 消费与离线恢复 | 先保存评分、再保存 store、再转换。固定访问登记目录绑定原运行身份与用途。 | 每臂 source factory 一次、源窗口读取五次；转换失败后离线成功，换输出根或 checkpoint 不能退回访问。[C05][C06][C15] |
| P9 第二对 | 同删表/配方、20261008、单一运行、epoch100，持有效首对触发的 seal 才可进入第二对 F3。 | 假触发、改候选与改阶段次序被拒绝；首对触发输入不包含第二对可用性。[C05] |
| P10 调度与事故 | 签字、走查、空卡与无主线排队的提前训练条件；已定恢复权限和身份。 | 空卡但排队仍等待，访问不明保全，恢复限原运行。[C05] |
| P11 完整报告 | 三个 Q、四支持、全部主域对比、敏感性、双档剔窗和三系统安慰剂均进入报告。 | 缺少安慰剂被拒绝；描述行没有方向资格；单对不写方向。[C04][C05] |

## 入口与产物流

正式候选入口为 amendment01.release；请求按确切 SHA 读取，先验两臂门链，再从对账原件载入逐窗值，调用原 D5 生成首对指标带并写一次触发记录。公开发布由 publication 消费该记录与匹配 seal。入口的真实模式要求当场核实的 POSIX 属主与 0700 根权限。[C05][C12][C17][C18]

B4 的评分/store 入口为 coordinator 的受门控制流程，离线转换为 same_arm 的新臂入口。实现选择使用 CL173 原 build_slice 的相同字节码、私有 globals 和明确的新臂 token，输出新的原生臂切片格式。旧系统集合在演练中逐次核对。这个工程选择及其差异已纳入源码锁定。[C05][C06][C14][C15][C16][C25]

| 生产者 | 产物 | 消费者与核对 |
| --- | --- | --- |
| CL131 评分 | actions/windows/SUMMARY，先落盘 | CL169 store 与原 metrics。同臂原件身份由门链绑定。[C06][C15][C24][C26] |
| CL169 collect/save | 逐动作 store，评分已读目标在内存复用 | 私有身份 CL173 转换入口核 Top-1/minADE/mode、行键与 store 摘要。[C06][C13][C16][C24] |
| 新臂转换 | 明确臂、种子、运行、checkpoint 的切片 | 原 metrics 的 J/H/Hdel 逐窗对账，结构零与 1e−9 分别验收。[C06][C13] |
| 历史对账和逐臂 gate 链 | B3 与两臂合格回执 | coordinator 先验再消费访问；release 验两臂后才计算触发。[C05][C14][C17] |
| D5 与四支持统计 | 原/共同支持、日表、各带和 SE | 受限触发、逐 Q 终局和完整描述报告。[C04][C05][C12][C19][C20] |

首份 WALK 的提交检查指出第七步第一句缺少逐句引证。r2 为同一句补上原依据，首次原稿和回执保留，交付以 r2 为准。[C02][C03][N01]

## 验收与范围

[逐性质计划](ACCEPTANCE_IMPLEMENTATION.md) 与 [最终运行前绑定](records/parent_acceptance_03/pre_run.json) 先于执行保存。独立子任务的产物进入主验收后，父进程再次执行了统计、store/converter 和正式入口测试。运行前后代码摘要一致。[C07][C08][C28]

[范围审计](records/SCOPE_AUDIT.json) 覆盖本回合与两个子任务的真实工具记录，合计 51 条命令、47 项文件变更。远端和删除命令匹配均为零，显式文件变更均落在本实现根内。测试子进程的间接写入由参数、脚本、结果和最终摘要清单覆盖。快照之后的工作为本机审计、草稿、提交回执及清单。[C21][C22][N01]

本轮使用显式合成 scorer provider，验证原评分数值流程和接入顺序。真实 CL100 provider、原生 F3 现场依赖、登记源数据与受限根权限仍需真实放行走查绑定。本机合成测试里的权限拒绝验证了真实模式的入口约束。[C05][C06][N01]

## 交付与尚待绑定的实件

随附 [DESIGN 差异草稿](DESIGN_IMPLEMENTATION_DELTA_DRAFT.md)、[WALK 草稿](WALK_IMPLEMENTATION_DRAFT_r2.md)、[EVIDENCE 草稿](EVIDENCE_IMPLEMENTATION_DRAFT.md) 和 [候选模板](CANDIDATE_CONFIG_TEMPLATE_r2.json)。模板中的 null 是待绑定实件。[C11][N01]

原输入没有点名既有 DESIGN/WALK/EVIDENCE 正本的确切路径与摘要，因此三份草稿作为可并入该放行包的实现差异附件交回。具体待补项为现有包身份、实际加载的 CL100/F3 包、真实 B3 旧表与切片来源、两个用途的访问登记、权威窗口与掩码身份、第二对的预绑定运行与恢复权限，以及当时的资源、排队和存储证据。[C01][C11][N01]

| 角色 | 原件 | 支撑内容 |
| --- | --- | --- |
| 前提 | 派发、确认记录、修订 r5 和冻结设计 | 本轮范围、S3、估计与全部接受规则。[C01][C02][C03][C29] |
| 前提 | 原输入绑定与原 CL169/CL173/CL131 源码 | 接口、身份限制、数值生产者和消费者。[C23][C24][C25][C26][C27] |
| 前提 | 最终预绑定、三段原始输出和结果 | 本机 P1–P11 合成结论。[C04][C05][C06][C07][C28] |
| 背景 | 旧 B7 范围和历史 store 耗时 | 后续 WALK 的成本估算来源。[C23][C27] |
| 工具 | 源码锁定、差异、三份工具投影与审计 | 写入范围及复审定位。[C09][C10][C21][C22] |

[最终验收结果](records/parent_acceptance_03/RESULTS.json) · [源码和依赖锁定](IMPLEMENTATION_LOCK_r2.json) · [交付摘要清单](SHA256SUMS.txt)

```claims
C01 | sha | cl857_cl417_handoff_session_2/gate_cl844/DISPATCH_CL770_IMPLEMENTATION_CONFIRMED.md | 31b4abe69ab54d1eb5d395c2b1776f182d53ee3fe08f3d0f8126452dca5aaee2
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C03 | sha | cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C04 | output | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/parent_acceptance_03/00.stdout.txt | regex ^STATISTICS_TERMINAL_PASS  | exactly 1
C05 | output | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/parent_acceptance_03/02.stdout.txt | regex ^RELEASE_SYNTHETIC_PASS 484$ | exactly 1
C06 | output | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/parent_acceptance_03/01.stdout.txt | regex ^P7_P8_PASS  | exactly 1
C07 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/parent_acceptance_03/pre_run.json | 9f77b3102bcd3bec5cdc3c166f744d5b4e6bf9b5b70c759cf32cab706cd0843f
C08 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/ACCEPTANCE_IMPLEMENTATION.md | 2245f3c5cc00a5e68a2a3c61d2d99701c589d4a836fe3bfe9a848ad29afb5c42
C09 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/IMPLEMENTATION_LOCK_r2.json | 57cad4cc4ef4c2ed9a563d358b6b4b14387a68881c73a97ce0c9aa3ef3676294
C10 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/IMPLEMENTATION_r2.diff | d2a61e1fab04e2341a26b5292f176fc1abdc877c6bda8ba8845d99f2408a388f
C11 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/CANDIDATE_CONFIG_TEMPLATE_r2.json | 77d7f6ae1202842d56b8b64bb1f2a244080c871dabb8e954cbb10716d7963f07
C12 | exec | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/release.py | f28b152325218dfa52fba84bc3a42724ac19981e81856e2ca951a280dea85258
C13 | exec | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/same_arm.py | 3669b211b2248c9cf45d1f355e5c5dcbe8067bc5b42cd56ba133c3d51678d6f5
C14 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/coordinator.py | 73 | contains "def score_after_audit"
C15 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/same_arm.py | 200 | contains "def score_and_store"
C16 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/same_arm.py | 293 | contains "types.FunctionType(original.__code__, namespace"
C17 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/evidence.py | 126 | contains "def verify_pair"
C18 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/publication.py | 27 | contains "def publish"
C19 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/statistics.py | 94 | contains "def vehicle_jackknife"
C20 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/terminal.py | 38 | contains "def terminal_statement"
C21 | output | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/scope_audit.stdout.txt | regex ^SCOPE_AUDIT_PASS 51 47$ | exactly 1
C22 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/SCOPE_AUDIT.json | 7bcb5eac5641730209d387396e8ef2c5219a06ee113067adc1834ed545b70d45
C23 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/input_bindings.json | e33ba4bd30dc6387e5be22bf0c4896fee553fc4dbf2249017c8a57025a7f11af
C24 | line | cl169_seed3_posthoc_replication/cl169_store.py | 51 | contains "def collect(ES, ledger_dir, truth, L, SCORE_FRAMES, log=print)"
C25 | line | cl173_label_converter/code/cl173/convert.py | 118 | contains "if system not in SYSTEMS:"
C26 | line | cl131_post_seed2_tools/tools/cl131/scoring.py | 134 | contains "def score_ledger"
C27 | sha | cl770_cl417_eval_implementation/RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md | 7a8964b80fd7a509d5af20e8fd60205e2c3bdd79093878b4de43f7ef8dcbc903
C28 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/parent_acceptance_03/RESULTS.json | 405a61e6d3171152d89101b75eec2c5d0c56e94953bef4c01923558b121c859c
C29 | sha | cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
N01 | nocode | Draft production binding checklist, limits of this local delivery, and future review sequence. These are procedures and scope statements, not claims that real execution occurred.
```
