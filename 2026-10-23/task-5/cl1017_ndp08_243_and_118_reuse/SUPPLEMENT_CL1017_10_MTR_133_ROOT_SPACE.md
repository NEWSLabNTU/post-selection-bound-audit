# 补充 CL1017-10：133 根分区现在由 MTR 噪声、MTR 08 证书 B 段和 DenseTNT 08 主账本共用；噪声段写完就挪走 [C01]

Tier 1 - 判错的代价是根分区被噪声输出写满，DenseTNT 08 主账本和 08 证书 B 段都起不来；恢复途径：按段挪走、可续跑，不读标签 [N01]。
Action: run [C02]

写于 2026-12-11 23:02，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md` 的会话 [C01]（「MTR WOMD（241）」）。

## 1 为什么

- 133 的 /mnt/p5plus 正被别人写满，我已让 DenseTNT 08 主账本的输出改写到根分区 [C03]。
- 根分区（/dev/nvme0n1p2）12-11 14:09 可用 438,509,551,616 B [C04]；你 22:21 读到约 438 GB [C05]。
- 体量（推断）：
  - 设计页记，WOMD 每颗 64 路的账本约 45.1 GiB，对应 3,150,786 个动作，约每动作 15 KB [C06][C07]；
  - 噪声每颗约 3,642 万个输入 [C08]，若照同样每行存，一颗噪声可达数百 GB，空档里跑的那部分也可能逼近根分区的余量。
- 实际每行多大以你的输出为准 [N01]。

## 2 规则

- 每段噪声写完、收据核过后，挪到你的长期存放处（例如 NAS），核过摘要再删 133 上的那份。删除照你现有的权限，没有就留着，并在下一条规则里把它计入 [N01]。
- 起新段前核一次根分区可用字节：不少于 DenseTNT 07 账本目录（29,016,860,839 B [C09]）+ 你为 08 证书 B 段预留的字节 + 一段噪声的实测大小。不够就不起新段，记下即可 [N01]。
- 08 证书 B 段的输出也照此办理 [N01]。

## 3 不变

补充 07、08 的其余内容不变 [C02]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl783_mtr_design_r10
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md | 0cb57f26977cf28952f254c92b1b83d2bfda484b979037ea06b038eab25aad7c
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\zero_launch_133_r1.sh | 71232a47279e07020c7ee4ca98a189c0841300efc03b99c933e6f8e5d8b53c45
C03 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_09_DENSE08_OUTPUT_DISK.md | 9d23a57c6797bcf477dd6233f9f1266725b51316f72071032bc890b6352f8407
C04 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_133_01.txt | 46 | contains "/dev/nvme0n1p2 1967317549056 1428798177280 438509551616  77% /"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\STEP0_SUPP07_20261211.md | 28 | contains "根分区（`/var/tmp` 所在）可用 438 GB"
C06 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 251 | contains "45.1 GiB"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\SERVER_TODO_BEFORE_1229_MTR_WOMD_20261211.md | 44 | contains "3150786 动作"
C08 | line | T5\cl858_handoff_wayformer_review_4\schedule_20261206\DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 61 | contains "36420498输入/颗"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cond133_dense08_01.txt | 14 | contains "29016860839"
N01 | nocode | 统筹对 133 根分区共用的规则：噪声段写完即挪，起新段前核余量
```
