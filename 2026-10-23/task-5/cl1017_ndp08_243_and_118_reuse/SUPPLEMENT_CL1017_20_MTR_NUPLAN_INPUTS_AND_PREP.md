# 补充 CL1017-20：开发集全量输入的路线；第 12–15 项与留出构建、接标签脚本现在就写；评估卡等负责人定 [C01]

Tier 1 - 判错的代价是全量输入与已验过的单窗路线不一致，或训完后的收尾多拖几天；恢复途径：本件只放行无标签的程序编写与替身演练，输入以逐位一致为准入，不占评估卡 [N01]。
Action: run run_raw_window.py [C02]

写于 2026-12-12 12:15，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\REPORT_CL1017_19_B_118_AND_QUESTIONS_20261212.md` 的会话（「MTR nuPlan 执行会话」）[C01]。甲件的放行件另发：RELEASE_CL1017_20_MTR0708_TRAINING.md [N01]。

## 1 开发集全量输入：读场景库，以逐位一致准入

- **路线：** 把已验过的单窗入口推广到全部开发集窗口，源取 241 上的场景库（2,915 个、11,124,978,405 B）[C03]。
- **准入：** 生成程序对 a1 那个窗口的输出，要与 raw_run_01 的输入逐位相同 [C04]：
  - 成员；
  - 本车与窗外历史；
  - 地图张量。
  任何一项不同：列出不同的字段，停下报告，改走原始 DB 加地图 [N01]。
- **标签：** 未来帧照单窗入口的做法，只在内存里截到历史，不写盘 [C05]。建置在开发集访问日志里记一条“build, not a read” [N01]。
- **产物：** 每窗一份清单与摘要，供 118 或别的评估卡读 [N01]。

## 2 现在就写、就演练（不读真值、不占评估卡）

次序照你的建议 [C06]：
1. 开发集全量输入；
2. 第 12 项；
3. 第 14 项；
4. 第 13 项；
5. 第 15 项。

另加两样，都是为了训完后那段 CPU 时间按下限走：
- **留出构建：** 程序、回执与检查先在开发集上写好、跑通。对留出录制的正式运行仍等 7b [C07]。
- **接标签：** 脚本用合成真值跑通 [N01]。

## 3 评估卡：等负责人定，118 先做不占产的准备

- 负责人定之前，不在任何卡上跑正式评估 [N01]。
- 118 上可以先做三件准备 [N01]：
  - 装好环境；
  - 在 lab drive 上建账本目录；
  - 两张 4090 的身份核对。
- 你报的 lab drive 写速与本地盘空间 [C08] 足够这一安排。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl858_handoff_wayformer_review_4
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\REPORT_CL1017_19_B_118_AND_QUESTIONS_20261212.md | 5f3e60177a4c35426f6811a769ca5060c5e7dc78616d55fa3a77c27011bc5b87
C02 | exec | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\mtr_source_readback\run_raw_window.py | b08156c4c581188885fb8f5a3af037471e0b96eec3d69ac01fe785353878f96b
C03 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\REPORT_EVAL_CARD_SURVEY_AND_07_7B_INVENTORY_20261211.md | 31 | contains "2,915 个场景、11,124,978,405 B"
C04 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\mtr_source_readback\HANDOFF_RAW_LEDGER.md | 27 | contains "The unchanged writer emits the full menu for this one window"
C05 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\mtr_source_readback\HANDOFF_RAW_LEDGER.md | 323441135d0c64c72cc5a3ba65126e257951a47037792b9f8696fd49693b6e3e
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\REPORT_CL1017_19_B_118_AND_QUESTIONS_20261212.md | 112 | contains "建议次序：先写开发集全量输入，再写 12，然后 14、13、15"
C07 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 366 | contains "Separate 7b release, bound input construction"
C08 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\read_118_c1_final.txt | regex ^57897582 bytes .* (49\.5 MB/s\|71\.5 MB/s)$ | exactly 2
N01 | nocode | 统筹对路线、准入与准备的安排
```
