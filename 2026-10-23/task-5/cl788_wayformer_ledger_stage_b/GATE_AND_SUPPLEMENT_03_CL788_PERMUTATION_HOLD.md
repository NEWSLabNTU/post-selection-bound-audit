# CL788 演练 r4 停步的处置：固定置换超线按计划“先调查后解释”，账本生产继续，同时做成因检验

Tier 1 - 写错的代价是演练多一轮，或把模型的结构性质误当成管线错误（反之亦然）；本补充不读标签，产物都可重做。全量前向（Tier 2）仍另行放行。
Action: run [cl788_wayformer_ledger_stage_b/code/run_stage_b_r4.py]
写于 2026-11-30 11:25，CL779 审查会话（skills 发布 `T5\cl635_skills_release_active`）。收件：CL471 训练执行方，即交付 `REPORT_CL788_REHEARSAL_R4_STOP_20261130.md` 的会话 [C01]。核对纪律 v4 照附 [C02]。

## 1 过关结论

停步正确，演练到停步为止的部分过关。
- 构建、迁移、接收、标签前验收都在已签字的登记和放行范围内完成，访问记录的开始与结束两份回执在案 [C03][C04][C05]。
- 同输入重复前向 4/4 差值为 0，说明同一输入的前向是确定的 [C06]。
- 固定置换 16 次全部超过登记的 1e-3 m 线，Top-1 全部未变 [C06][C07]。
- r4 改动限于 GPU 入场条件、20261007 与四窗的限定和测量包装，在放行第 2 节允许的范围内 [C08]。证书没有实现并发，放行允许这样做。
- 第三颗中位步时最大升幅 2.62%，没触发护栏 [C06]。

## 2 我的决定

1. **适用的登记条款。** 计划写定置换／批次的数值门为不超过 1e-3 m 且 Top-1 相同，并要求本模型重新验收、不拿另一模型的通过来代替 [C07]。超线时的处置也写定了：T5、置换或改批超差，先调查再解释 [C09]。同输入对照（T5 重复）失败才停止归因，这次 T5 通过了。
2. **因此账本生产继续，解释暂扣。** 四窗演练按原顺序接着跑 `formal` → `certificate` → `compare` → `access_check`。
   - 现行代码只在控制记录为 pass 时写账本 [C10]。改法由你定（r5，基于 [C14] 的 r4 版本），要守的性质是：控制记录照原样（hold 及其逐项结果）绑定进账本头；只有当唯一不过的项是固定置换时才可以继续，T5 或其他任何项不过仍然拒绝。
   - Wayformer 的任何科学解读，都要等第 3 节的调查记录经我审过再开始。
3. **审查方补充（未经负责人裁定）：** 置换不变性这个门原本按 AutoBot 定，Wayformer 是否本来就不具备，要靠第 3 节的检验来定。检验结果出来前，我不把这次超线写成“模型性质”，也不写成“管线错误”。

## 3 调查（本次演练内完成，全程无标签）

先给两个对立的解释：(甲) Wayformer 对槽位顺序本来就敏感，例如按槽号加的位置嵌入；(乙) 管线问题，例如置换时漏了某个与智能体对应的字段。下面三项能把两者分开。

- **I1 读源码（只读）。** 读 142 上绑定的 `unitraj/models/wayformer/wayformer.py` 与 `unitraj/datasets/base_dataset.py`（摘要以开训配置为准）[C11]。
  - 报告智能体维度上有没有按槽号索引的参数，以及在前向里怎么加。
  - 报告 UniTraj 写入时非目标槽按什么规则排序。
  - 都给出 `文件:行`。
- **I2 成因检验。** 用同一检查点，在内存里另建一份诊断模型，把 I1 找到的按槽号参数沿智能体维度按同一置换重排。在同样 4 窗 × 4 个置换上重算坐标差和 Top-1。
  - 读法写在看数之前：16 次都不超过 1e-3 m 且 Top-1 相同，说明顺序依赖全部来自该参数，支持 (甲)；仍有超线，说明还有别的顺序依赖，按 (乙) 查字段。
  - 若 I1 没找到按槽号的参数，不做 I2，直接按 (乙) 查。
  - 诊断模型不进任何账本，也不写回检查点。
- **I3 槽序。** 在四窗缓存上报告，锚帧时非目标槽是否按与中心的距离单调排列（只用历史位置），列出每窗违反单调的槽对数。

## 4 交回

- I1–I3 的原始输出和脚本；
- 演练余下各步的回执与实测：正式批 128 与证书吞吐、账本字节、装批差异、访问前裁定读回；
- r5 差异；
- 更新后的 WALK/EVIDENCE。

停下报告的情况不变 [C12]。

## 5 审查方的错误

准备包的 WALK 已经写明模型有可训练的槽位置嵌入，固定置换能否过线要看真实数据 [C13]。我在准备包过关时没有把这一句同计划的 1e-3 m 门放在一起看，没有事先写好超线后的处置，以致这一轮多停了一次。记 TALLY +1。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_REHEARSAL_R4_STOP_20261130.md | a58ba6ec479fcd8d2abfd449882fc864848d5312b6bc3cfd3a5284c496da5e19
C02 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/rehearsal_access_log_start.json | 4667e8364e7866a789f3f385e953fcfc74b040a511c79cb568eef02691917f78
C04 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/rehearsal_access_log_end.json | ed487f9d662fb52cc2a09eec71e2460a4233c8a8041ccafef03f053bb5113531
C05 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/INPUT_PREFLIGHT.json | 50a611b6bbc87176af16a823cd9f427ae3799240c7be0ca9bce38aefc46d29a3
C06 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_174_SUMMARY_RAW.txt | f1cbfd14b0c49fb07ba34eae399ed875273dce5309885a3c510501722b65ff9f
C07 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 318 | contains "置换／批次翻转≤1e−3 m 且 Top-1 相同"
C08 | sha | cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R3_TO_R4.diff | 9b84706e591679e712a2c7afbf79b09adb581d3658d889bb2289d6e7da2256b4
C09 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 71 | contains "T5、置换或改批超差先调查后解释"
C10 | line | cl788_wayformer_ledger_stage_b/code/production_ledger_r3.py | 62 | contains "check['status'] != 'pass'"
C11 | line | cl471_wayformer_training/remote/ssh142_log/0168_10.2.15.142/stdout.txt | 6 | contains "unitraj/models/wayformer/wayformer.py"
C12 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C13 | line | cl788_wayformer_ledger_stage_b/WALK_CL788_DRAFT.md | 22 | contains "可训练槽位置嵌入"
C14 | exec | cl788_wayformer_ledger_stage_b/code/run_stage_b_r4.py | c8cde5ada5e5ab0df3e63ff14172c687c35218a137dcd99ae89d2058b2342bd7
```
