# CL782 把关：CL739 补充 11 交付（最终部署包与正式冻结记录，未签）

级别 2 - 写错的代价是 GPT 终审与负责人签字落在一个与审过的 r5 不同、或 07 绑定不对的包上；恢复途径是签字与外部时间戳推送都还没做，本轮只用合成收益。
Action: none
写于 2026-11-30 01:36，写补充 11 [C01] 的审查会话。skills 发布 `T5\cl635_skills_release_active`。对象：交付 [C02]。不运行任何东西，只写本目录。

## 1 结论

接受。最终包 [C03] 与 r5 包 [C04] 只差两个文件，语法树相等、07 副本与冻结候选 [C05] 逐字节相同，都由我独立重算；241 上 30 项测试通过，恒等组 05 输出对 r2 相同，读数对 r5 第二次运行只差 `addendum07_sha256` 一处。冻结记录 [C06] 对定稿稿 [C07] 的改动只在三处。两处文字缺口记在第 3 节，并入下一次冻结记录的修订，不另开一轮。

## 2 核对表

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 交付文件完整 | 设备上对 `SHA256SUMS_CL739_SUPP11.txt` 跑 `sha256sum -c` | 22 行全部 OK |
| 2 | 包的差异范围 | 我解开最终包与 r5 包逐文件求摘要比较 | 都是 49 个文件；不同的只有 `cl162/run_planted.py`（439c69eb → 711fa069）与 `inputs/addendum07_bound.md`（ece1c6bb → cc02811c） |
| 3 | `run_planted.py` 只改注释 | 我 `diff` 两份并各自 `ast.dump` | 只有时限注释那一行不同 [C08]；都是 572 行；语法树相等为 True |
| 4 | 注释里的数 | 注释原文对 `records/s3_durations_run1.out` [C09] | G 最大 214.5 s、P 最大 33.3 s、16.8 倍，与重算一致 |
| 5 | 包内 07 副本 | 我 `cmp` 包内副本与冻结候选 | 逐字节相同，摘要 cc02811c… |
| 6 | 241 测试跑的是最终包 | `run_final.sh` [C10] 以 `code_final` 为工作目录；测试日志里出现的代码目录全是 `code_final` | 成立 |
| 7 | 测试清单 | 我对比 r5 第二次运行与本次日志 [C11] 的测试名 | 只差一项：包内 P34 换成包外 P34F；其余 29 项相同。30 项 ok，没有失败的检查 |
| 8 | 第 1 条性质仍成立 | 本次日志的 P33 与 P28R 行 | sigblock 2.13 s、hang 2.29 s 结束；两例必须失败 32 s 内不结束；P28R 七种注入照旧 |
| 9 | 恒等组读数 | 我把 `s11_final_*` 与 `s09_r5b_*` 的读数展平逐键比较 | G 408 键、P 154 键，各只差 `.addendum07_sha256`，值为 cc02811c…；`binding` 字段仍是合成表的固定文字 |
| 10 | 05 输出与不留进程 | `cmp05_s11_final_*`、`cmp07_*`、`run_final.status` | 两项 `RESULT=SAME`；读数比较 `differing_paths=1`（就是上一行那一键）；`watchdog_processes_left 0` |
| 11 | P34F 的必须失败 | 本次日志 P34F 行 | 多改 `.policy` 时判出两处；值仍为测试值时判失败 |
| 12 | 冻结记录改动范围 | 我 `diff` 定稿稿与正式记录 | 标题一行；开头插入 10 行取代说明（最终包摘要、两处差异、07 副本摘要、当前事实、241 确认、状态“定稿，待签”）；勘误行最后一句改为已在最终包改正并给出证明文件。其余相同 |
| 13 | 验收计划先于运行 | `records/acceptance_plan_digest_r12.txt` 首行时刻；`records/check_final_package_run1.out` 修改时刻 | 摘要记下早于首次检查运行 |

## 3 两处文字缺口（并入下一次冻结记录修订）

- 冻结记录没有写包外的 P34F（`tools/test_cl739_supp11_p34.py` [C12]）及“包内 P34 现在按设计会因 07 摘要不同而失败、不再运行”。日后有人照包内测试清单重跑会看到 P34 失败，记录里应当写明它被 P34F 取代。
- 合成表读数的 `binding` 字段仍写 “test value until the frozen addendum 07 is bound”。真实表走解锁分支，记的是解锁键的说明，不受影响；改这段文字要动第三个文件，不值得。记录里写一句说明即可。
- 处理：这两句交给 GPT 一侧终审时一并列为已知项；终审若要求改冻结记录，就和它的意见一起改；若不要求，就在走查与证据 r2 那一轮补进记录。否决的做法：现在为两句说明单开一轮执行，代价一轮，且终审之后可能还要再改一次。

```claims
C01 | sha | T5\cl782_cl739_final_package_dispatch\PROMPT_CL739_r2_SUPPLEMENT_11_FINAL_PACKAGE.md | 85ec88de7d597b3b0fcb15324de2682b6f4a4423c8784ebcc75a22cb83158733
C02 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP11_CL739.md | 8a274c062d6e6b743cada95c807db1cc0ce2b84d19de328fcbc0a8d4b08e505c
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_final.tar | dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate_r5.tar | d22ab0ccca23eacb7732578759e9528aeaa0728b9e474838be6db5a4c5e85ef5
C05 | sha | T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md | cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3.md | 8a1c184de41084ff45b148ae89246b21a2f9ec5125af566fce270ee8342a7449
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3_FINAL_DRAFT.md | 96ff3a33811bedb0e547689cb0dd893becc0d7452160c23676280bedb0789cd9
C08 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 48 | contains "G_direct max 214.5 s, P_del max 33.3 s; 3600 s = 16.8x the max"
C09 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\s3_durations_run1.out | 9837efdf4698155133b76ab6154a5aa024e6fdf0d1b6c35338483bcf904dbe94
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\fetch_final\files\run_final.sh | 13 | contains "cd $R/code_final"
C11 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_final\files\logs\tests_supp11.log | b2b525328e6910214481614f9500b758a91e26b938b794352749f3de8390199c
C12 | sha | T5\cl739_v1_3_and_stage0_dispatch\tools\test_cl739_supp11_p34.py | c92c75b2f401d5f36b15a0c3648552920e2730abbbe9e017ddf36ab1ba7b2acd
```
