# CL829 r2 第 0 步停点｜241 WOMD 归因写入范围冲突

Tier 1 - 误判会使 WOMD 成员验收跑出派工给定的写入边界；按新的书面绑定可恢复。
Action: none

## 第 0 步与停点

1. 派工 r2 的字节摘要与用户给定值一致 [C01]。同目录 CLAIMS 回执记录同一摘要，尾行为 `RESULT: PASS`，第 0 步脚本复算的 22 项摘要绑定全部匹配。原始输出在 `records/step0_bindings.txt` [C02][C03][C04]。
2. 派工要求在 241 原样运行绑定的归因脚本 [C05][C06]。同一派工将 `/home/thsxw/cl722_supp06_20261129/` 列为唯读源，并将 241 的写入指定到 `/home/thsxw/mtr_formal_241/` [C07]。绑定脚本要求工作目录等于源目录 [C08][C09]，随后在源目录下创建 `training_identity_disclosure/` [C10][C11]，用独占创建模式写入 `womd_extra_mtr_training_keys.tsv` 和 `summary.json` [C12][C13][C14]。改工作目录会触发脚本自带的范围检查 [C09]。已保存两边的原始行号及源码 [C15]。
3. 执行停在纪律 A.4、A.9 与 C 第 0 步 [C16]。建议补充派工绑定一份归因脚本新版本，将源目录保持唯读，并把输出根单独绑定到 `/home/thsxw/mtr_formal_241/`，保留现行物理身份字段、输入绑定与归因判据 [N01]。收到新脚本摘要和补充派工后，从第 0 步重核。

## 验收计划与完成范围

本次完成第 0 步的派工、回执及摘要验证，随后定位写入冲突。其余派工理由的逐条核对因停点中止。P1–P14 验收计划、四台主机的第 1 步读数、入口与工具、成员核对、聚类、冒烟、GPU 验收和六份配置草稿均待执行。本次未发起 SSH，未访问训练、开发、留出或评估数据，也未启动训练或计算 S1 误差。

## 前提文件与检索范围

| 角色 | 文件、调用或范围 | 支撑 |
|---|---|---|
| 前提 | `DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md` 与同目录 `CLAIMS_DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.txt` | 1、2；收到字节身份、授权路径、退出条件 |
| 前提 | `records/step0_bindings.txt`，由 `check_step0_bindings.py` 读取已点名文件，按派工 claims 的摘要及用户给定派工摘要比较 | 1；本地复算的原始值 |
| 前提 | 绑定脚本 `supp06_womd_train_extra_keys_241.py` 及 `records/step0_womd_write_scope_r2.txt`，后者由 `show_step0_womd_write_scope_r2.py` 从派工与源码提取 | 2；工作目录守卫与写入位置 |
| 前提 | `DISPATCH_CHECK_DISCIPLINE_v4.md` | 3；遇到有证据的矛盾即停 |
| 背景 | `research-core/SKILL.md`、`ENVIRONMENT.md`、CL675 偏离草稿 r2、CL824 决定 r2、10-30 训练入口裁定、CL783 r10_r7 标题及匹配摘行 | 当轮收件、规则与背景。除此之外的摘要绑定文件按字节计算摘要 |
| 工具 | 三份本地检查脚本、PowerShell 摘要与读行命令、文件名检索、Git 文件差异、v5 提交检查 | 生成原始核对和本停点回执 |

文件名检索限于 CL829 任务目录，逐文件读取限于规则文件、派工绑定文件和当前任务产物。实际 CLAIMS 回执存在。最初试读的 `.CLAIMS.md` 拼法没有对应文件，随后由任务目录的文件名检索定位正确回执 [N02]。未定位到当前 Codex 对话的本地 JSONL，停点报告以下面的工具调用人工扫描补足。服务器读数和 SSH 记录均无。

## 破坏性命令扫描与工程偏差

来源为本次 Codex 可见工具调用，从收件到停点报告生成。人工核对的写入调用为 `apply_patch` 新建本任务草稿和检查脚本、`New-Item` 建 `exec/records/`、`Out-File -NoClobber` 写原始输出，以及提交检查为停点报告写同目录回执。删除、移动、覆盖已交付文件、SSH、远端写入、训练启动、进程信号以及仓库提交或推送均未执行。首次绑定复算和证据提取均在本机。

纪律 E 记录：首次证据行提取因「写到点名目录之外」同时匹配停点条款与 P14 而退出，原始输出见 `records/step0_womd_write_scope.txt`。原始行由 `records/step0_womd_write_scope_diagnostic.txt` 保留。修正版把两个匹配分开保存，比较的两份源文件与其余匹配项保持原样。差异见 `records/step0_womd_write_scope_diff.txt`，修正版复跑一次，输出见 `records/step0_womd_write_scope_r2.txt`。停点报告首次提交检查将 Git 的命令参数识别为代码行为断言，改用「Git 文件差异」后复查，首份回执保留 [N02]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C02 | sha | T5\cl829_mtr_formal_training_entry\CLAIMS_DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.txt | 4b4f50cd9a53a300adff75a14d2929061a4de92cc3acd99a543749adf8d20048
C03 | output | T5\cl829_mtr_formal_training_entry\exec\records\step0_bindings.txt | regex Digest-bound claims parsed: observed=22 expected=22 | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\records\step0_bindings.txt | regex Digest binding failures: observed=0 expected=0 | exactly 1
C05 | sha | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | d62cdc9a86c55a10b5af327587859481f41dc0f1baf5585065663a7384f643b3
C06 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 44 | contains "照它原样在 241 上跑"
C07 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 132 | contains "写在新建的 `/home/thsxw/mtr_formal_241/`"
C08 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 15 | contains "ROOT = Path('/home/thsxw/cl722_supp06_20261129')"
C09 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 93 | contains "if Path.cwd() != ROOT"
C10 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 132 | contains "out = ROOT / 'training_identity_disclosure'"
C11 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 133 | contains "out.mkdir(mode=0o700)"
C12 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 134 | contains "target = out / 'womd_extra_mtr_training_keys.tsv'"
C13 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 135 | contains "with target.open('x'"
C14 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 141 | contains "with (out / 'summary.json').open('x'"
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\records\step0_womd_write_scope_r2.txt | c6fe2a1c978410ca23e002634417634168965478af87fb2f0a893aed02bc0205
C16 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 等待裁定的建议，不是现行程序行为
N02 | nocode | 执行范围和自查记录，不是程序行为断言
```
