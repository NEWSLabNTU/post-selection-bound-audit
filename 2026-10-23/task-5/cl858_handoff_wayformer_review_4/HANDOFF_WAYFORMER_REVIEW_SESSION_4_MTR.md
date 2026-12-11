# 交接：MTR 线交给新审查会话“Wayformer 装批修订审查（4）”

Tier 1 - 交接写错的代价是新会话按错的状态放行或重复派发，执行方再次停下；恢复途径是每个状态都绑到原文件摘要，新会话开工先按第 0 节逐项核。
Action: none
写于 2026-12-01 16:29，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：新会话“Wayformer 装批修订审查（4）”。本交接接替第 3 版交接 [C02] 管 MTR 线。会话名由负责人起，后文提到会话一律用名字。

## 0 开工顺序

1. 每个研究任务先调用 skill `research-core`。之后按它第 7 节路由：交付或停点用 `delivery-gate-procedure`，派发与补充用 `executor-dispatch-writing`，读结果与定阈值用 `result-reading-discipline` [N03]。负责人要求调用时每次真调用，不说“已加载”。
2. 读假设与推理账本（Google Doc `10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU`），重点读末尾 2026-12-01 的几条：12:39、12:57，以及本交接写成时追加的一条。再读研究日志（`13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk`）末尾。
3. 读 `T5\cl635_skills_release_active\ENVIRONMENT.md` 和本交接。
4. 本机 T5 是 `D:\Codex\2026-10-23\task-5`，设备桥里是 `$HOME/mnt/task-5`。不连服务器，服务器状态只来自执行方报告，标为“执行方报告，未核”。

## 1 本线范围

MTR 是第三个模型（UniTraj 实现）。本会话管：
- CL722 的转换、中继与 WOMD 上传交付的把关；
- CL829 正式训练入口：派生、验收、三颗种子、两个数据集的正式训练；
- S1 通过线（参考反向实现的单精度验收）；
- 之后的评估。

卡型（负责人已定，见 CL829 r2 第 8 条 [C03]）：nuPlan 在 142 的 GPU 1 整卡 A100；WOMD 在 118 的 RTX 4090，一次一颗。

## 2 各线的现状（写作时）

### 2.1 CL829（执行会话“MTR正式训练入口执行”）

- 在用的文件：r2 [C03]，补充 01 [C04]、02 [C05]、03 [C06]、04 [C07]、05 [C08]。负责人 16:26 说补充 05 已发出 [C08]。
- 最近一份停点是第 2 步 118 环境 [C09]，补充 05 已作答：批准三项精确例外。这批例外按负责人 10-31 的规则须由他批准 [C10]。
- 补充 05 之后，执行方目录里已出现新的工作文件（准入夹具计划、验收比较脚本），还没有新交付 [N01]。下一份交付到时，先读它的结论字段，再按 `delivery-gate-procedure` 第 1 节逐项核。
- 补充 04 的裁定：
  - 每个数据集一份物理成员集合，三颗种子共用；
  - 每颗种子一份有序清单，等于参照模型同一颗种子的回放次序。nuPlan 对 Wayformer，WOMD 对 AutoBot v2，v2 三颗都是 `data_order_seed` 等于 `seed`；
  - 入口按清单原样读取，不再打乱；
  - 聚类用 20261006 那份清单，KMeans 种子 20261201。
- 执行方报告的进度（执行方报告，部分已核）[C09]：
  - WOMD v2 三颗次序已回放，每颗 486,484 条，前两颗完整摘要与 CL213 记录一致；
  - 入口已由 142 部署的 Wayformer 入口派生；
  - 四项双精度梯度测试通过，单索引反例被拒。

### 2.2 S1 通过线（定稿等负责人一句同意）

- 问询包第 2 版 [C11]。Fable 答复 [C12]；Codex 答复 [C13]，提交检查通过。审查方事先封存的判断 [C14]，答复都回来了，可以打开。
- 两方都推荐 B，与封存判断一致。封存里“至少一方提出先验界”的概率是 0.55，结果两方都提了；这一条要记进 CALIBRATION。
- 审查方 13:0x 给负责人的裁定提案（还没写成文件），内容如下：
  - 四种梯度、两种卡型，逐元素满足 |ref − x| ≤ γ_n·S + n·2^-125，γ_n = n·u/(1−n·u)，u = 2^-24，在 float64 中比较 [N02]；
  - x 是同一份 float32 输入升到 float64 后的结果，S 是各项乘积绝对值之和；
  - n 按索引结构计数。n = 0 时结果须恰为 0；出现非有限值即失败；
  - 原核在同一输入上独立跑 5 次，每次都须满足同一界，否则 S1 作废、停下报告；
  - 只报告不设门：参考与原核各自的最大“误差/界”比；
  - 输入：合成集，含精确可表示的 2 的幂探针，要求逐坐标完全相等，还要覆盖不等计数、-1 槽位放非零值、整行 -1、未引用 key、行内重复 key；真实集取初始权重下正式加载器的前 4 个微批（一个累积窗口），6 个编码层、6 个解码层各调用点都截取，同一份字节喂给参考、原核和基线；
  - 参考实现不得用受 TF32 影响的 matmul、bmm、einsum；
  - 线定稿前不计算任何单精度误差。
- 不采纳的意见与理由：
  - Codex 的“定义域证书”。非规格乘积会让正确实现被判“无法判定”；实测 1e-30 × 1e-10 在 float32 里就是非规格数。
  - Codex 的超累加器。普通 float64 求和的误差比所需余量小约 16n 倍，已验算。
  - Codex 的非零乘积计数，改用结构计数。
  - Fable 的部分训练检查点、fast-math 编译选项。界按 S 等比缩放，下溢已由余量覆盖。
- “以原核误差为标尺”这句是审查方写的，不是负责人原话 [C15]。B 把标尺落在原核的算术模型上，并由有效性条件验证，在审查方授权之内。
- 负责人同意后要做三件事：
  - 写四栏对照记录：原判断、两方意见、现判断、理由；
  - 在 CALIBRATION 记一行；
  - 写成 CL829 补充 06 交负责人发。执行方到验收那一步才用得上它。

### 2.3 CL722（执行方：CL722 转换与中继会话）

- 补充 10 [C16] 已发：改绑中继脚本；WOMD 上传等 CL739 抽取进程少于 2 个时再做。
- 中继在跑，nuPlan 已到第 10 批附近，`records\supp10_20261201\` 下有 08:24Z 的输出 [N01]。还没有交付，也没把关。交付来了，先核组装产物与证书，再核 WOMD 落地证书。

## 3 必须用的工具（本日起，靠脚本拦，不靠承诺）

- `T5\cl834_reviewer_dispatch_conflict_check\access_block_check.py` [C17]。
  - 每份要执行方读、跑或写的派发与补充，都附 `access` 清单，见 skill `executor-dispatch-writing` 第 5 节第 12 条。
  - 跑 `python3 access_block_check.py --t5 <T5> <文件> [同任务在用的其他文件]`，拒绝数为 0 才提交。
  - 每一条要追到管辖原文或脚本本身；工具只查清单内部一致，不查出处。
- `T5\cl836_reviewer_superseded_check\superseded_check.py --t5 <T5> <草稿>` [C18]：绑定了已被同名新版取代的文件就拒绝。
- 提交检查 `T5\cl801_reviewer_tools_v5\commit_gate.py` [C19]：
  - 写法是先文件、后 `--expect-sha <本地草稿摘要>` [C19]；
  - 它会把 `2026-12-01 16:29` 填进文件，所以文件内容在检查时会变；
  - claims 块里字面的竖线写 `\|`。
- `T5\cl834_reviewer_dispatch_conflict_check\handover_digest.py <T5> <相对路径...>` [C20]：交给负责人的路径与摘要，只从它的输出复制。它读旁边最新的 PASS 回执里的填后摘要，并对盘上文件重算。
- 设备桥：
  - 提交后等几秒再核摘要；落成旧字节就用 force 重提，第二次还落旧就换新文件名；
  - 被拒的回执改名加 `_REFUSED_..._superseded`；
  - 不能删文件，可以 mv；
  - 检查输出写到 `$HOME`，不写 `/tmp`，那里会和别的会话撞名；
  - 大范围 grep 必须限定子目录并加 timeout，负责人曾中止过一次过慢的检索。

## 4 今天的 13 个错误（新会话对照着避免）

- **漏输入或漏读写：**
  - CL829 r1 用记录键作成员；
  - 漏了现成的归因脚本；
  - 补充 02 漏第 0001 批，以及 `raw_identity.jsonl`（归因脚本读取的输入 [N01]）；
  - 接手时没查补充 08 绑定的中继脚本。
- **要求与禁令互相冲突：**
  - CL829 r2 把一个目录设为只读，绑定的脚本却要在其下写；
  - CL833 r2 要求核对一个禁止打开的文件。
- **没读产生它的代码，或没追取代链：**
  - r2 只写了一个次序；
  - 补充 02 引了已作废的 v1 配置路径。
- **交出去的摘要是填时间之前的草稿摘要：** 两次。
- **没把执行方的提交检查标注类拒绝归为工程：** CL833 因此停下。
- **可预见的失败没给退路：** 118 环境例外没让第 1 步先实测。
- **阈值自己定：** 没先问询 Codex 和 Fable；问询包第 1 版有缺口，也没分开写两份派发。
- **根因：** 按自己心里的流程写派发，只核写出来的句子。对策是上面第 3 节的脚本，并对照 skill `research-core` 第 6 节。我已提出 skill 修改卡片，负责人是否保存未知 [N01]；开工时读 skill 现文确认。

## 5 待办（按顺序）

1. 把关 CL829 补充 05 之后的下一份交付；冒烟、验收与正式启动按 `pre-launch-gate` 先交两份文件。
2. 负责人同意 S1 提案后，写四栏对照、CALIBRATION 一行和 CL829 补充 06。
3. 把关 CL722 补充 10 的中继交付和 WOMD 落地证书。
4. 每份交付把关后追加账本一条；长会话压缩前更新记忆与日志。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl828_handoff_wayformer_review_3\HANDOFF_WAYFORMER_REVIEW_SESSION_3_MTR.md | 0ee9625145c5d4ed197d5295a9523d4e2707048fbf6e5582284b6f1d2ac400bf
C03 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C04 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_01_CL829_R2_WOMD_ATTRIBUTION_WRITE_SCOPE.md | 0a3a366c52d4f2661bf445d092fd167ee1a46198e4f0cde3a9cbc5b0f0616065
C05 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_02_CL829_R2_READ_SCOPE.md | 67b7c36e64bc25c21e40b2ab0748f67e080a1d8840a49f144b41716657a7075e
C06 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_03_CL829_R2_ACCESS_BLOCK.md | d8e8a1eab5e83bdca27d45f40bda7ea44404a586b1cc06d3d1468727b91eeaa4
C07 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_04_CL829_R2_TRAINING_ORDER.md | 17a220d516a81a02d105bd629e55208efc0f365df48661df13ab9cce0de523ba
C08 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_05_CL829_R2_ENV118_EXCEPTIONS.md | 4e2aaa11cd762ba13e6e3b05bca41bd533bea03526e97c0e61eab8aa1205950f
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP2_118_ENVIRONMENT.md | b86aaad4ee52c4d416c6c520f4823d2f385d91ca363bcbf801cb980b1e8a5f6f
C10 | line | T5\cl94_ledger_a_entrypoint_rev\APPROVAL_NOTE_CL_v0_94_rev2.md | 27 | contains "具体条目仍须实测后批准"
C11 | sha | T5\cl831_s1_line_consultation\CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD_r2.md | ed77390391844ea6c4fbef1e3b6134c018721edf86fb1526198d6a2cd8318c25
C12 | sha | T5\cl831_s1_line_consultation\fable_response.md | 45902c2f17636bd4305580985f50c252bf3d88841382b166b8e88333e9dc1dd0
C13 | sha | T5\cl833_s1_line_codex_answer\ANSWER_CL833_S1_PASS_LINE.md | 0e9f07d16f09b1b1414a36e95a741078d6277c2766a03e91f11be9ddbfbc0dd1
C14 | sha | T5\cl832_s1_line_own_judgement\OWN_JUDGEMENT_S1_LINE.md | cc2a59c6594285517d69146d9d178e915bba1cda396ffea9e8fd8be3923f572c
C15 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 19 | contains "以原核误差为标尺"
C16 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_10_CL722_RELAY_REBIND_AND_WOMD_PHASE2.md | f7e8b5d188e66b527696dc839801e99b5135b6d8cf9e1918bfe068c0bb73ddc1
C17 | sha | T5\cl834_reviewer_dispatch_conflict_check\access_block_check.py | 1f462762edd5f415b6c3a7467d92210c6da63c08ef5acf6f0aa733f39bd992eb
C18 | sha | T5\cl836_reviewer_superseded_check\superseded_check.py | b107e9352078368b14716c85c9c39c29202017454b4c89c6394abda1032690ec
C19 | sha | T5\cl801_reviewer_tools_v5\commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
C20 | sha | T5\cl834_reviewer_dispatch_conflict_check\handover_digest.py | 9fe66067028f862ef74b251e08f81895d5232be570889c91fec8f784235f6100
N01 | nocode | 写作时的目录观察或未知事项，不是对代码的断言
N02 | nocode | 数学判据的提案，未定稿
N03 | nocode | 工作流程与工具用法说明，不是对代码行为的断言
```
