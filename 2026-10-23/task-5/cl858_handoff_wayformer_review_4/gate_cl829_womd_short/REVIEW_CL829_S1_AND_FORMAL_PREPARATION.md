# CL829：S1 接收与正式配置接续

Tier 1 - 本次接收数值验收并准备正式启动输入；配置错误可在实际训练前改正。本文件不放行正式训练。
Action: approve T5\cl131_post_seed2_tools\phase_b\ssh_log.py

输入为本次合并报告、其原始证据和三颗正式草稿；输出为正式配置及实际目标解析记录。现场工作限既有任务目录内的文件准备、只读核对和不进入训练的配置解析，不占 GPU、不增加实验。执行入口沿用已绑定 SSH 包装器。[C01][C05][C09][N01]

## 本次复核结论

| 项目 | 依据 | 结论与用途 |
|---|---|---|
| 交付身份 | 合并报告及本机复核记录 | 报告摘要相符，72 个文件绑定均相符。[C01][C02] |
| S1 | 实际比较器、逐调用原始输出、结果清单及事先补充 | 接收。24 次调用的原始记录与结果清单一致，保存的 96 个最大误差见证重新计算一致；最大利用率为 0.49987783601667707。[C02][C03][C04][C06] |
| S1 结论边界 | 事先补充 | 已足以支持验收参考路径的用途。本轮不加批次、不加精度保证、不重跑；不是模型有效性或全输入域数值结论。[C06][N01] |
| S5 与计时 | 合并报告及其中的恢复说明 | 保留描述性质：原核终点距离包含恢复段；严格／非严格计时有不同共卡负载，不能据此声称严格模式更快。[C01][N01] |
| PC 清理 | 清理记录及合并报告 | 记录报告的 11 份副本与传输负载清理；不由历史空闲容量推断启动时容量，也不重复删除。[C01][C07][N01] |
| 正式配置 | 三颗候选与解析记录 | 本机静态字段已补齐；目标机器上的路径／回执解析尚未完成，不能称为正式启动门通过。[C05][N01] |

S1 的复核没有重跑 GPU，也没有重新计算未保存的全部张量元素；结论依据实际比较器的逐元素逻辑、原始调用记录以及独立复算的最大误差见证。比较器按独立槽枚举计算 FP64 基准，区分 query/key 与 value 的实际宽度。[C02][C03][C04]

## 已接续完成的本机材料

材料位于本文件同目录的 `formal_candidates`，包括三颗配置、三份运行登记和正式运行申请；文件列表及摘要见解析记录和各配置的绑定。[C05][C08][C11][C12][C13]

配置保留三颗种子、40 轮、微批 64、累积 4、原核反向、严格模式、原训练成员／次序／意图点和 241 GPU 0。科学参数不因本轮配置补全改变。[C05][C11][C12][C13][N01]

补齐的存储字段是既有预算接口的具体数值，不是新增机制：每颗输出预算 64 GiB，单次保存硬限 2 GiB，日志 16 GiB，恢复副本 2 GiB，失败留存 2 GiB，核验记录 16 MiB；三颗申请合计 192 GiB。沿用本地预算方式，空闲底值沿用原 WOMD 配置的 1 字节；实际启动仍由既有入口核对整颗预算是否容纳得下。[C08][C11][N01]

这些是分配额度，不宣称一次短测能证明文件大小上界。短测检查点约 784 MB，40 轮约 31.36 GB／颗；64 GiB 留给既有日志和运行文件。PC 副本沿用已批准的独立种子目录及既有 20 GiB 空闲底值，不能按两个硬链接重复计算实体占用。现场直接用实际容量完成既有准备，不另做磁盘或网络基准测试。[C01][C07][C10][N01]

首颗链摘要在三份候选中显式为 null：现行配置解析器允许正式后续种子不依赖首颗链摘要；三颗串行的负责人裁定继续有效，不将 null 解释为允许并行。[C14][N01]

本机调用了现行配置解析与流程检查；因本机为 Windows，局部采用 POSIX 路径语义评估 Linux 字段。三份通过的是这一层，尚未调用目标机器的完整选项解析。首败与本机适配错误记录在解析记录中，不冒充目标实测。[C05]

另发现一处直接影响正式运行的遗留接线：草稿的归档等待为 12,600 秒，但所绑 PC 接收器的二进制传输仍为 1,200 秒。已另存 `pc_archive_one_241_formal.py`，程序逻辑差异为把该传输超时对齐到 12,600 秒；原文件保留。候选已绑定新摘要。此修改不改变检查点内容、逐张量回读或训练步数。[C10][C15][C16][N01]

## 执行方接续范围

这是把现有正式启动材料完成的一次接续，不是新增验收阶段。复用已通过的 S1、S2、独立启动、S3、S5、配对计时和既有副本回读记录；不跑新增正反例、不做新冒烟、不再提交“仅工程候选待审”的版本。[C01][C06][N01]

1. 采用同目录三颗候选及对应登记／运行申请。在既有授权目录内落地登记、申请和配置；保留这次派生的摘要及相对候选的实际差异。[C05][C08][N01]
2. 完成已批准 PC 归档目录和接收环境的准备，生成真实就绪回执并把其摘要填入相应配置。沿用既有单文件接收器；不增加守护进程或监控框架。目标配置里的请求、回执和 PC 子目录应与实际接收链一致。[C10][C15][N01]
3. 使用实际 241 文件调用现有配置解析、流程检查和 MTR 选项检查，停在运行时初始化之前。只读核对既有输入绑定、实际空闲容量及指定卡信息；不构造模型、不做前后向、不进入训练。实际绑定路径不能以本机 POSIX 语义核对代替。[C17][N01]
4. 一次交回最终配置／登记／申请／就绪回执的原始字节和摘要、实际解析输出及接收安排。普通路径、字段接线或传输问题在本范围内自行闭环，不需要负责人逐项裁定；科学参数、通过线和实验预算之外的变更不在此授权内。[N01]

后续正式训练仍为 241 GPU 0 的三颗串行。是否可运行按实时剩余显存与实际需求判断，不能因另有计算进程而拒绝。本次准备不启动训练。最终 Tier 2 审查、WALK／EVIDENCE 和放行由审查（4）负责，不能让执行方把占位回执或本机解析结果标成启动批准。[C01][C06][N01]

## 阅读边界

本轮闭合：S1 补充、比较器全文、逐调用原始数据与结果清单、报告文件绑定、正式配置字段与现行解析分支、PC 接收器全文及超时差异。S5／计时沿用报告披露的描述边界，不将它们重新解释为额外通过门槛。完整训练运行时的 Tier 2 全依赖复核和实际目标解析仍未闭合，本文件不声称已完成它们。[C01][C02][C03][C05][C06][C10][N01]

采用 research-core 和 CL635 当前核对纪律；负责人本轮禁止增加无关防护、测试项目、多余代码及防御性机制的要求优先，不把旧技能的一般建议变成新任务。[C18][N01]

```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | 241 | /home/thsxw/cl870_mtr_5090_short
READ | 241 | /home/thsxw/cl722_supp06_20261129/products
READ | 241 | /home/thsxw/mtr_formal_241
WRITE | 241 | /home/thsxw/mtr_formal_241
FORBID | 241 | /home/thsxw/.nv
FORBID | 241 | /home/thsxw/womd_training
```

既有系统库只读访问与连接方式继承已接受的 241 续行补充；本轮不访问 dev、留出或评估数据。外部目录的系统操作不在本次授权内。[C19][N01]

访问表前四行描述包装器内历史删除白名单的字符串，不是本次远端访问目标；本次命令不使用这些路径。包装器本机记录写入已列出的日志目录。[N01]

SUPERSEDED-OK ssh_log.py 本次沿用已绑定的 241 包装器；其他任务的 cl447_s15 派生件不是本线入口。
SUPERSEDED-OK pc_archive_one_241.py 此绑定保留修改前原件作差异依据，执行候选为本文件另列的 formal 派生件。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_241_SHORT_ACCEPTANCE.md | 91ad6833d79be76991b62b3e54e41f3d6c34911c0f8225290ef88d4b4ef2b0d8
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_womd_short\review_readback.json | 18a83391ff99768adf9ffd5e655ccc84382c8a6ef85e9114f759167162714618
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\check_attention_s1_real.py | 199f1977391b175547145fc540181d2125c06a9e0bc641dfa0c99d4ea8f2fa6d
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_s1_result.json | c39ad85eaf398eb3a1f55e1d7ed4dc85ec07dd63e376879891e2801bc5c7f396
C05 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_womd_short\formal_candidates\PARSE_RESULTS.json | 73ffc27d7a9e52e6709840b748f379b2cfe059b409bf087d2c4b1fe6f2138922
C06 | sha | T5\cl858_handoff_wayformer_review_4\s1_review\SUPPLEMENT_CL829_S1_MINIMAL_FINAL.md | 1f33e645dd174ebed3a61c1f61c3c52bd299d494a4f3986cfad94e9bf715d04f
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_pc_archive_cleanup.json | 12f1a7e7597107d26415f65cc6e3d3a0bde24722ef600860e32c8db99478a53b
C08 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_womd_short\formal_candidates\FORMAL_RUN_APPLICATION.json | 598fbaf80a39e8237b7caf577901e1d8146a9ef4a20da92a1b425112468a03f0
C09 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\pc_archive_one_241.py | 82d012e58ac1e93857d8498dc5b34143e7204ceda76b11508ed80bd18c598b5b
C11 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_womd_short\formal_candidates\MTR_WOMD_S20261006_CANDIDATE.json | d6e9b37dcaf105b16d26c75e5d8665dccdffb638311c6a64281961270b55059a
C12 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_womd_short\formal_candidates\MTR_WOMD_S20261007_CANDIDATE.json | 11eb29d881fb420ecff5eeefe59ba56d7970ac6e43e49c9fce1583f5b90f0d27
C13 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_womd_short\formal_candidates\MTR_WOMD_S20261008_CANDIDATE.json | 5059f219bb4a11c1c2c984c031aac52775d7d57c7790766cb160b38351e362f8
C14 | line | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\entry_config.py | 413 | contains "follow-up seed no longer needs"
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\pc_archive_one_241_formal.py | 49ec0863ca23cf3382cf4f6dc8b9f7b5cad61a60c07eada5c86c34c523d2904c
C16 | line | T5\cl829_mtr_formal_training_entry\exec\pc_archive_one_241_formal.py | 148 | contains "12600"
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\mtr_runtime.py | 30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b
C18 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C19 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\SUPPLEMENT_CL829_241_ENV_ACCEPT_CONTINUE.md | 6afd78bd2475431746f5d29179100108e878530959b79712874ee81001eba9cc
N01 | nocode | 本轮审查结论、配置额度选择、授权范围及工作分工；不声明尚未发生的目标验证或正式放行。
```
