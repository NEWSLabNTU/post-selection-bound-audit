# 把关记录：CL826 r2 读标签前 P6 停止——停止成立，错在我的 r2 P6 输入

级别 1 - 写错的代价是用一个不能失败的演练放行训练标签打分，正对照的符号与臂序检查形同虚设；恢复途径是全部未读标签，演练可改输入重跑。
Action: none
写于 2026-12-01 10:28，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。输入：停止报告 v2 [C01]、P6 原始输出 [C02]、进程回执 [C03]、验收计划 [C04]、核验脚本 [C05]、D5 实现 [C06]、我的 r2 [C07]。

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 交付摘要清单 24 项 | 摘要清单 [C20]（去 CR 后逐项校验） | 全部 OK（已核） |
| 脚本与 D5 运行前后未变 | [C03] 的 script_before/after、d5_after [C08] | 相等，退出码 2（已核） |
| 植入层在两臂逐窗原始 J、`daily_tables` 之前 | [C09][C10] | 是；每窗常数 34/32，或 35、33 对 32（已核） |
| 两块都正：观察 FAIL，原因 observed_se_zero | [C11]；D5 在标准误为 0 时返回无带 [C12] | 属实（已核） |
| 交换臂与 (+3, −1) 的 FAIL 原因 | [C13][C14] | 同为 observed_se_zero，不是因符号；两例都没有检验到臂序或 Y 块取负（已核） |
| 四日例 FAIL 原因 | [C15] | X 块 insufficient_days，原因正确（已核） |
| 训练标签、dev 资产打开 0 次；16 条命令、无删除无 SSH | [C16][C17] | 执行方读数：计数来自其脚本与扫描底单，我无法从文件独立复核进程实际打开 |
| P1 本地台账头与互换反例 | [C18] | 正例通过、互换被拒（已核） |
| P2 至此只取出期望路由摘要 | [C19] | 与报告一致，句柄核对未执行（已核） |

## 2 结论

停止成立，执行方处理正确：没有改判据、没有改输入重跑。错在我的 r2 [C07]，不在执行方。

**我的错。** r2 的 P6 规定每块每窗加同一常数，日表在块内恒定，样本方差为 0，按 D5 实现必然无带 [C12]。所以：
- 两块都正的例子不可能 PASS；
- 我写的"(+3, −1) 演练正是要抓漏掉 Y 块取负"不成立：漏掉取负后 Y 日值仍恒定，同样无带、同样 FAIL，这一例在该故障下不能失败 [N01]；
- 交换臂一例的 FAIL 也只来自无带。

**哪条规则失效。** 我在 r2 里写了每个演练例的预期判定 [C07]，但没有把这些合成输入放进绑定的 `band` 跑一遍，也没有对"能抓到的故障"跑一个故障变体看它是否真的翻转。这属于已有规则"写预期前在产生它的代码上跑一遍"（research-core §3、gatekeeping 第 2 节第 1 条模式），TALLY +1 [N01]。按第 8 节第二次即改成机制：从本补充起，凡演练声称能抓某故障，验收计划必须含该故障的变体，并显示判定翻转。

**我做的试算（推断，日表层面，未经 `daily_tables`）。** 用原 `band` 在 19/20 日的日表上试：每日加块内均值为 0、样本标准差 1 mm 的固定扰动后，四例判定与原因都对上；去掉 Y 取负的变体使 (+3, −1) 翻成 PASS、使两块都正翻成 FAIL [N01]。

**下一步。** 发补充 01 [N02]，只改 P6 输入与验收要求；判据、r5、臂序、绑定代码都不动。

```claims
C01 | sha | T5\cl826_cl417_pc_train_scoring\run_01\REPORT_CL826_P6_STOP_R2_V2.md | a44fb2e075cdbfcb4eb57ac99fa1247b36e9d508f903df54e5a8d12ed2888b08
C02 | sha | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.stdout.txt | ab5a870886959f37d694d5221b2eee57bf98c263c84fcbfec97cfa71a003130d
C03 | sha | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.meta.json | dfea322e16f7a31dcced29ada3f6d0adeee265b74ced7d084e907ab01e686e06
C04 | sha | T5\cl826_cl417_pc_train_scoring\run_01\ACCEPTANCE_CL826_PRELABEL_R2.md | 4dc12336f216be310087ebf174437d0804c41dcc9a9a4aecf892e895166b63c9
C05 | sha | T5\cl826_cl417_pc_train_scoring\run_01\verify_cl826_p6.py | dd4254b2dbdf231866248324a4e3622f85830a3bcdcb6c136456519913fe48f4
C06 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
C07 | sha | T5\cl826_cl417_pc_train_scoring\DISPATCH_CL826_PC_TRAIN_SCORING_r2.md | ba10e59f72015ecb765a5c70b81ee67c94578e091c6daecba211971bd4f07469
C08 | output | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.meta.json | regex "script_after": "dd4254b2dbdf231866248324a4e3622f85830a3bcdcb6c136456519913fe48f4" | exactly 1
C09 | line | T5\cl826_cl417_pc_train_scoring\run_01\verify_cl826_p6.py | 117 | contains "left, right = (34.0, 32.0) if block =="
C10 | line | T5\cl826_cl417_pc_train_scoring\run_01\verify_cl826_p6.py | 153 | contains "tables, counts = d5.daily_tables(left, right, roster,"
C11 | output | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.stdout.txt | regex ^P6_CASE .*"case": "both_positive".*"reason": "observed_se_zero".*"observed": "FAIL" | exactly 1
C12 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 44 | contains "observed_se_zero"
C13 | output | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.stdout.txt | regex ^P6_CASE .*"case": "arms_swapped".*"reason": "observed_se_zero" | exactly 1
C14 | output | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.stdout.txt | regex ^P6_CASE .*"case": "plus3_minus1".*"reason": "observed_se_zero" | exactly 1
C15 | output | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.stdout.txt | regex ^P6_CASE .*"case": "four_X_days".*"reason": "insufficient_days".*"matched": true | exactly 1
C16 | output | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.stdout.txt | regex ^P6_STOP .*"dev_assets_opened": 0.*"training_labels_opened": 0 | exactly 1
C17 | output | T5\cl826_cl417_pc_train_scoring\run_01\records\scope_scan.stdout.txt | regex ^SCOPE_COUNTS .*"commands": 16, "destructive": \[\], "file_changes": 3, "remote": \[\] | exactly 1
C18 | output | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.stdout.txt | regex ^P1_LOCAL_HEADER .*"expected": false.*"observed": false | exactly 1
C19 | output | T5\cl826_cl417_pc_train_scoring\run_01\records\p6.stdout.txt | regex ^P2_ROUTE_REFERENCE | exactly 1
C20 | sha | T5\cl826_cl417_pc_train_scoring\run_01\SHA256SUMS.txt | df9cfbd579a3cb1562585c122d8045f8ead863576df67da9a3c3bfa73e984e2d
N01 | nocode | reviewer's algebra on constant day tables and a day-level trial with the bound band; inference, not a claim about the executor's code
N02 | nocode | names the next document to be written; no code behaviour
```
