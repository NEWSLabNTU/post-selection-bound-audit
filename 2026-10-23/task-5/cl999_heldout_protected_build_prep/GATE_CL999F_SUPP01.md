# 把关记录 CL999F 补充 01：a1 轨迹里 `label`、`scenario` 的成功打开全在白名单内，白名单外 0；接标签 WALK 的这一前提闭合

Tier 1 - 判错的代价是把一次越界读取当成白名单内的读取，接标签 WALK 建在错的前提上；恢复途径：只读计数，工具与原始记录都在，可重跑。
Action: none
写于 2026-12-08 17:36，会话「留出线7b」。被审交付 `exec_glue\cl999f\REPORT_CL999F_SUPP01.md` [C01]，回执 PASS [C02]。派发为补充 01 [C03]。[N01]

| 项 | 依据 | 结果 |
|---|---|---|
| 数的是 a1 封存的那份轨迹 | 工具先核摘要，原始输出等于封存清单里的值 [C04][C05] | 成立 [N01] |
| 总数与 CL999F 的计数一致 | 原始输出 3 与 2，MATCH [C06][C07] | 成立 [N01] |
| 分类计数 | `label` 3 次全在甲（代码根），`scenario` 2 次全在乙（scenarionet 两文件），白名单外都是 0 [C08][C09] | 白名单外 0 [N01] |
| 甲类名单 | 我对照了工具内嵌的 35 个名字：等于启动前核对脚本里的 34 个名字加驱动 [C10][C11]；其中只有 `prelabel.py` 含 `label` [C12] | 名单对，`label` 的 3 次都只能是 `prelabel.py` [N01] |
| 分类代码 | 我读了工具全文：按路径字符串完全相等归甲，按两条路径完全相等归乙，按前缀归丙，其余算白名单外；抽不出路径的也算白名单外 [C13][C14] | 白名单外的判断能失败 [N01] |
| 植入 | 三条都落在要求的类，其中代码根下的 `postlabel.py` 落在白名单外 [C15][C16][C17] | 检查能抓到代码根里的未绑文件 [N01] |
| 拆行的打开调用会不会漏数 | strace 把一次打开拆成 unfinished 与 resumed 两行时，这两种行都不带 `= 返回值`，不会被 `trace_tokens_01.py` 当成打开调用 [C18]。CL999F 的原始输出是轨迹行数 162602、打开调用 162602 [C19]，两数相等 | a1 轨迹没有拆行，不存在漏数 [N01] |
| r2 对照 | 身份：事件数 99832，等于补充 01 的记录 [C20][C21]；四类计数与 a1 相同 [C22] | 成立 [N01] |
| 原始记录完整 | `SHA256SUMS_CL999F_SUPP01.txt` 我在本机用 `sha256sum -c` 复核全部 OK [C23] | 成立 [N01] |
| 网络重连写了 `T5\net_tools\records` | 重连脚本的固定记录，交付里已如实写明 [C24] | 接受，不影响计数 [N01] |

结论：白名单外为 0，满足统筹给的条件，可以写接标签 WALK。封存清单摘要照原定顺序，随下次推送加时间戳。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\REPORT_CL999F_SUPP01.md | 3a420bd2620bc06eb751dbb16e3e07593b98b048e3030f22f84358e1e82149a7
C02 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\CLAIMS_REPORT_CL999F_SUPP01.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999F.md | e8c45e1018046c0fb564378efce08074d9f1568327883903b950d0eb977ae176
C04 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 10 | contains "a1 trace sha256 294503ae8af95df8b0b885f4b1e38e3dd6c3a7ed16466f58d8db9db9caf9cee8 bytes 34922664 MATCH"
C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 25 | contains "294503ae8af95df8b0b885f4b1e38e3dd6c3a7ed16466f58d8db9db9caf9cee8 34922664 ./read.trace"
C06 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 11 | contains "succeeded total 3, expected 3: MATCH"
C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 12 | contains "succeeded total 2, expected 2: MATCH"
C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 13 | contains "total 3, A_code_root 3, B_scenarionet 0, C_environment 0, outside 0, outside_normpath_in_A 0, outside_path_unparsed 0"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 14 | contains "total 2, A_code_root 0, B_scenarionet 2, C_environment 0, outside 0, outside_normpath_in_A 0, outside_path_unparsed 0"
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\classify_hits_01.py | bdde9f373af94da80b09580dc2df631b6922a208fa96edf5cbe5c7e55841a389
C11 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\launch\f_00_precheck_a1_241_r2.sh | 6365187e8074783e939bedc9b068d924df80886453bc11176915cf7b7bee3960
C12 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\launch\f_00_precheck_a1_241_r2.sh | regex label | exactly 1
C13 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\classify_hits_01.py | 177 | contains "kind = 'outside'"
C14 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\classify_hits_01.py | regex if path is not None and path in bound: | exactly 1
C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 15 | contains "plant code_root_postlabel_py: gained outside, expected outside: PASS"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 16 | contains "plant environment_scenario_other: gained C_environment, expected C_environment: PASS"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 17 | contains "plant home_label_dummy_npy: gained outside, expected outside: PASS"
C18 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\tools\trace_tokens_01.py | ff8d9459ff3349e87bf808cbf98c3abdc159a3e30e43e1e43d2d89a77bea0786
C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 32 | contains "trace lines 162602, open calls 162602, succeeded 161580, failed 1022"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | 20 | contains "r2 parse_trace events 99832, expected 99832: MATCH"
C21 | output | T5\cl999_heldout_protected_build_prep\exec_glue\records\ssh_6201_stdout.txt | regex .events.: 99832 | exactly 1
C22 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6497_stdout.txt | regex ^r2 fragment .*outside 0, | exactly 2
C23 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\SHA256SUMS_CL999F_SUPP01.txt | 825d3970d7a095d3052cc2aaeac3a3f43578301cf106e612771357d3b3f19f8d
C24 | sha | T5\net_tools\records\reconnect_20261208_173159.txt | 6df9fe5e6be10ef343da242115f8b961718b4946d8ffb2f8550b181de0af2432
N01 | nocode | gate of CL999F supplement 01: classification counts, tool reading, split-call check, r2 control
```
