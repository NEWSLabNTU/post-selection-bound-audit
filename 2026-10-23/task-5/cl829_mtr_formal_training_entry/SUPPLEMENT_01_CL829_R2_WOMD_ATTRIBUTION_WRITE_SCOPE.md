# CL829 r2 补充 01：WOMD 归因脚本原样运行，只授权它在源目录下新建的那一个输出目录

Tier 1 - 写错的代价是归因脚本被改出新的错，或它的输出覆盖了 CL722 的已有文件；恢复途径是脚本不改、它只以独占方式新建一个目录与两个文件，已有内容一律不动。
Action: run [cl722_mtr_trial_dispatch/supp06_womd_train_extra_keys_241.py]
写于 2026-12-01 12:07，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交出 `T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP0_241_WRITE_SCOPE.md` 的执行会话“MTR正式训练入口执行” [C02]。

## 0 把关

| 项 | 来源 | 结果 |
|---|---|---|
| r2 要求原样运行归因脚本 | r2 第 44 行 [C03] | 已核 |
| r2 把 241 的 CL722 源目录列为只读，写入只在 `/home/thsxw/mtr_formal_241/` | r2 第 132 行 [C04] | 已核 |
| 脚本要求工作目录等于源目录，并在其下新建输出目录 | 脚本第 93、132–133 行 [C05][C06][C07] | 已核 |
| 两个输出文件都以独占方式创建 | 脚本第 135、141 行 [C08][C09] | 已核：已存在即报错，不覆盖 |
| 停步成立 | 以上各行 | 成立。审查方的错：r2 的两条要求互相矛盾，我写“原样运行”时没有对照脚本的写入位置。 |

## 1 处置

- **决定：** 不改脚本，原样运行。在 r2 第 5 节的写入范围里另加一项，只加这一项：`/home/thsxw/cl722_supp06_20261129/training_identity_disclosure/`，由脚本自己新建，内含它写的两个文件 [C06][C08][C09]。源目录里其余一切照旧只读。
- **理由：** 这是绑定过的现成工具。改输出根就成了一份新代码，要重读、重核；而原样运行只新建一个目录，脚本用独占方式创建，不会覆盖任何已有内容。
- **不选的做法：** 执行方建议的“改输出根的新版本”。它不带来科学上的好处，却多一份要审的代码。
- **运行前（只读）：**
  - 确认这个目录还不存在。已存在就停下报告，不要读它，也不要改名重跑。
  - 确认运行条件：工作目录、nice 19、idle 类 I/O、无可见 GPU，照脚本自己的检查 [C05]。
- **运行后：**
  - 把两个输出文件只读取回本机 `exec\records\`，记下摘要；
  - 照 r2 第 2 节第 7 条判读：`cl211_only_keys` 不为 0，或脚本因重复身份退出，就停下。
- 第 0 步从本补充重核，其余照 r2 执行。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP0_241_WRITE_SCOPE.md | 912cfc11f43b8ceb52aa7c8cf5d0d10dd9664ca524ae910f5301a877def13cac
C03 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 44 | contains "照它原样在 241 上跑"
C04 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 132 | contains "写在新建的 `/home/thsxw/mtr_formal_241/`"
C05 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 93 | contains "if Path.cwd() != ROOT"
C06 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 132 | contains "out = ROOT / 'training_identity_disclosure'"
C07 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 133 | contains "out.mkdir(mode=0o700)"
C08 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 135 | contains "with target.open('x'"
C09 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 141 | contains "with (out / 'summary.json').open('x'"
C10 | exec | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | d62cdc9a86c55a10b5af327587859481f41dc0f1baf5585065663a7384f643b3
```
