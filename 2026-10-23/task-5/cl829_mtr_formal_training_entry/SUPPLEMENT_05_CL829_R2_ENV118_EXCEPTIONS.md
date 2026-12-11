# CL829 r2 补充 05：118 环境例外表三项精确条目（发出本补充即负责人批准）

Tier 1 - 写错的代价是 118 上的 WOMD 验收建在未经核准的环境上；恢复途径是例外表只放行三项逐字精确的条目，任何别的环境问题仍停，表改动产生新的配置摘要。
Action: approve [cl829_mtr_formal_training_entry/exec/entry_r2/train_entry.py]
写于 2026-12-01 13:51，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：执行会话“MTR正式训练入口执行”（最近交付 `T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP2_118_ENVIRONMENT.md` [C02]）。

## 0 为什么要负责人批准

- 例外条目的规则是负责人 10-31 定的：条目逐项精确，具体条目须实测后另批 [C03]。所以这一停是对的，审查方不能代批。负责人发出本补充，即批准下面三项。
- 审查方的错误：142 和 241 上早就实测出同类条目 [C04][C05]，我在 r2 里给 118 指定环境时，没有让你在第 1 步先做一次只导入、不训练的实测，把候选表随第 1 步一起报上来。结果多停了一轮。

## 1 批准的条目

- 批准的就是你交来的候选表 [C06]，逐字使用，不增不改：
  - `lightning_fabric`：元数据缺失；
  - `metadrive`：缺 `__version__`；
  - `scenarionet`：缺 `__version__`。
- 审查方核过的依据：
  - 三项都与 142 已批准的条目同种类、同版本字段 [C05]；
  - `lightning_fabric` 和 `scenarionet` 的文件摘要与 142 相同 [C05][C06]；
  - `metadrive` 的 `__init__.py` 摘要与 142 不同（118 装在 site-packages 里，142 用源码目录），元数据版本同为 0.4.3。它只被传递导入，不在两个注意力算子与训练数值的路径上。差异照实写进运行记录。
- **适用范围：** 只用于 118 上 CL829 的冒煙、验收与三颗 WOMD 正式训练，配置里 `approved_environment_exceptions` 填这张表，入口见 [C07]。
- **完整性检查照旧：** 任何别的环境问题仍按原规则退出并停下，包括：
  - 已绑定文件的摘要不符；
  - 版本冲突；
  - 本表以外的模块或路径。
- 然后从第 2 步的冒煙继续。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry
READ   | pc  | T5\cl471_wayformer_training
READ   | pc  | T5\cl94_ledger_a_entrypoint_rev
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec
READ   | 118 | /home/thsxw/cl820
WRITE  | 118 | /home/thsxw/mtr_formal_118
WRITE  | 118 | /home/thsxw/labdrive_home/mtr_formal
```

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP2_118_ENVIRONMENT.md | b86aaad4ee52c4d416c6c520f4823d2f385d91ca363bcbf801cb980b1e8a5f6f
C03 | line | T5\cl94_ledger_a_entrypoint_rev\APPROVAL_NOTE_CL_v0_94_rev2.md | 27 | contains "具体条目仍须实测后批准"
C04 | line | T5\cl471_wayformer_training\ENTRY_DIFFERENCES.md | 57 | contains "完全同类"
C05 | sha | T5\cl471_wayformer_training\remote\approved_env_exceptions_142.json | 65cb6ef88a9764423499e543d3ff85fdb31a21c818a8b40d0d2a9d56ad8d9ec2
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\ENV118_CANDIDATE_EXACT_EXCEPTIONS.json | 5d0622049eeaec3bd4b85c2fa4c16543538117fb73246b10c895828dc1e5f9a4
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\entry_r2\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
```
