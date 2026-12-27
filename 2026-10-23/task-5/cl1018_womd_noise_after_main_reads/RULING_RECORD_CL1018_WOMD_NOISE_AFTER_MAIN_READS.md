# 裁定记录 CL1018：WOMD 各线的噪声对照排在主线读数之后，不删，只改先后与读取次数 [C01][C02]

Tier 3 - 判错的代价是改动已签字的 MTR WOMD 附录 W 时写错范围，或有一条线仍把噪声挂在主线读取上，拖过 12/29；恢复途径：任何真值读取之前，按本件逐条改写各线的读取规格，读取前的 WALK 再核一次 [N01]。
Action: none
写于 2026-12-11 19:30，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

收件：

- 「MTR WOMD（241）」，即交付 `T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\RULING_20261211_S08_STOPS_SUPP01_CL1013.md` 的会话 [C03]；
- Wayformer WOMD 线，即交付 `T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\TODO_SERVER_CL992_TO_1229.md` 的会话 [C04]。

两个会话都只需记下本件，现在不用动手 [N01]。

## 1 负责人原话

- 18:55：“都同意，尽快安排” [C01]。
- 19:27：“同意照今晚同一条原则：噪声不拖主线读数，但是不代表噪声不做了，也不代表三条大幅度曲线不做了，而是调整优先级，先把论文主线，结论主句给做好，再补充辅助实验。” [C02]

19:27 这句话回答的是：MTR WOMD 附录 W 是否照同一原则修改（该附录已签字）。这句话就是这次修改的签字 [C02]。

## 2 裁定的内容

1. **噪声对照与三条大幅度曲线（0.3、1.0、3.0 m）都照登记做，不删** [C02]。
2. **先后：**
   - 先做各模型的主线读数；
   - 噪声生产排在主线读数的生产之后，先做 0.1 m 读法子集，再做三条曲线 [C02]。
3. **读取（审查方据第 1、2 条写出的执行方式）：**
   - 每颗的真值读取分成两次；
   - 第一次是主线读取，读一切不依赖噪声产物的登记读数，不等噪声产物；
   - 第二次在该颗噪声产物齐备后进行，读噪声对照项；
   - 两次都计入访问记录。
   - 判据、代码、阈值与三颗过门等分支规则一律不变 [N01]。

## 3 各线落到哪里

- **MTR WOMD（附录 W，签字 B）：**
  - 附录 W 原写“C12 的每颗一个进程规则管辖合并的 WOMD 读取” [C05]。噪声部分照第 2 节改为每颗两次读取：主线一次，噪声一次。
  - 正式先于证书的次序、证书不重拟合、其余所有条款都不变。
  - 补充说明 04 第 9–10 项及其全部幅度仍然照做 [N01]。
- **Wayformer WOMD（模块 v0.4，尚未冻结）：**
  - 模块写的是每颗只读一次 [C06]，待办里 P7 噪声排在 P9 读取之前 [C04]。科学冻结（②）之前，把 P9 改成不等 P7 的主线读取，P7 之后另读噪声。
  - 第 9–10 项与四个幅度照旧 [N01]。
- **DenseTNT、NDPNet：** 已写入补充 CL1017-02 [C07]。
- **AutoBot WOMD：** 已读完，不涉及 [N01]。

## 4 对论文的影响

主线句与贡献句不变。噪声读数到位后，照登记的读法和措辞写进论文；没到位之前不写噪声结论 [N01]。

```claims
C01 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 5 | contains "都同意，尽快安排"
C02 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "同意照今晚同一条原则：噪声不拖主线读数，但是不代表噪声不做了，也不代表三条大幅度曲线不做了，而是调整优先级，先把论文主线，结论主句给做好，再补充辅助实验。"
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\RULING_20261211_S08_STOPS_SUPP01_CL1013.md | 06cf9fce97d636e629ffac7eb4e753bac4a4e35a94fdd5583cbfade78a942891
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\TODO_SERVER_CL992_TO_1229.md | 101c8ce0309b367bc3bf789713245b9c4d816ef8b2add3e3fbfa5c230055c6b6
C05 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "one-process-per-seed rule governs the combined authorized WOMD reading"
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 143 | contains "每颗只读一次"
C07 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 48bb061721f9fbb64682c31c5dacf3189bcc115c5ac9ac3c8eb582fdf6215fed
N01 | nocode | coordinator's ruling record applying the owner's 18:55 and 19:27 words to the WOMD lines; nothing is run
```
