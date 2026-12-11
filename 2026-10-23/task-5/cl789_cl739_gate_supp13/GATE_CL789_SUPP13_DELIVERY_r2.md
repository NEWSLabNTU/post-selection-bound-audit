# CL789 把关：CL739 补充 13 交付（冻结记录 r3，未签）

级别 1 - 写错的代价是签字冻结的记录引错代码行或漏掉解锁要求；恢复途径是签字之前，记录未签、包未动。
Action: none
写于 2026-11-30 09:55，审查方。skills 发布 `T5\cl635_skills_release_active`。对象：交付 [C01]；补充 13 [C02]；裁定 [C03]。不运行任何东西，只写本目录。

## 1 结论

- 接受。冻结记录 r3 [C04] 照裁定做成：对 r2 [C05] 只有插入；三句、v1_3 段、r2 取代说明原样在；90 处引用我独立重查，在所指版本与 final2 里都成立；final2 证据的每个数与 241 日志一致；241 上无残留看门狗进程有原始输出。
- 下一步照他定的次序：附页 r2、走查与证据清单 r4（我写），然后 GPT 小范围差异确认。

## 2 核对表

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 交付文件摘要 | 我在 PC 上逐个求 sha256 | 交付说明列的 12 个文件全部相符 |
| 2 | 只有插入 | 我用脚本把 r2 的 156 行按次序在 r3 的 277 行里匹配 | 156 行全部按序出现；交付的 diff [C06] 没有删除行 |
| 3 | v1_3 段逐字保留 | v1_3 记录 [C07] 第 3 至 11 行 | 在 r3 里连续出现 |
| 4 | r2 取代说明保留 | r2 [C05] 第 3 至 6 行 | 在 r3 里连续出现；与新说明内容重复，执行方已说明取舍，我同意（保持只插入） |
| 5 | 三句 | r3 新说明 [C08] | 07 摘要全 64 位、“仍是测试值一类句子由本条取代”、“只换包内这一份副本并重跑 P31 与恒等组读数比较”都在 |
| 6 | 引用总数 | 我用自己的正则在 r3 正文（对照表之外）清点 | 90 处，与对照表 90 行逐个（行号，引用）对上，两边都无多余 |
| 7 | 84 行“该版该行” | 我解开 r1、r2、r3、r4、r5、最终包、final2 七个包，按表里文件摘要找到那一版的文件 | 84 行全部相符 |
| 8 | 84 行 final2 行号与内容 | final2 包 [C09] | 全部相符 |
| 9 | 6 处 final2 已无的语句 | 同上 | r4、r5 的 `DONE.json` 写出后继为 final2 的 atomic_output 写法 [C10]；r5 的 `MANIFEST.json` 写出后继 [C11]；r4、r5 的时限常量注释后继 [C12]；内容都相符 |
| 10 | final2 行数 | 我数 final2 与最终包的 `run_planted.py` | 582 与 572，多 10 行，与新说明一致 |
| 11 | P33 两个数 | `tests_supp11.log` [C13] | hang 2.24 s、sigblock 3.26 s，rc −9，阶段 timeout，DONE 在，与 r3 证据句 [C14] 一致 |
| 12 | 写记录报错、阻塞 | `faults.log` [C15] | final2 2.04 s、16.98 s；最终包两种 elapsed None；与证据句一致 |
| 13 | 发布中断 | 同上 | final2 两处 visible False，驱动判 engineering_failure 与 complete；最终包两处 visible True；Ran 2 tests，OK；与证据句一致 |
| 14 | 241 只读核对 | SSH #3294 原始输出 [C16]、请求脚本 [C17] | 请求摘要与脚本相同；rc 0；thsxw 下 `s07_watchdog` 进程 0；脚本只列进程 |
| 15 | 检查脚本未改 | 我对 `acceptance_plan_digest_s13.txt` 跑 `sha256sum -c` | 7 项 OK；摘要记于 03:07:42（+08），正式运行从会话扫描的第 077 次调用开始，在其后 |
| 16 | 四个检查输出 | 各 run1.out 末行 | 都是 RESULT=PASS |
| 17 | 会话扫描（按最小摘要抽中） | `scan_session_supp13.md` [C18] | 81 次调用，无子代理；两次 `rm -f` 都只删 scratchpad 里的干跑草稿；冻结前对检查脚本的编辑都在摘要记录之前 |

## 3 我对取舍的判断

- 取舍 1（r2 取代说明保留）：同意。备选“删去 r2 四行”会让 r3 对 r2 有删除，范围检查就不能用“只插入”一句话证明。
- 取舍 3（两处“第 48 行”原样保留）：同意，新说明已写明 final2 里时限常量的位置 [C12]，签字人不会读错。
- 取舍 4（证据只写日志里有的）：同意。最终包半截内容 `{` 是测试断言，不是打印出来的值，不写更准确。

## 4 带到走查 r4 的一点（不影响本次接受）

- final2 在 `MANIFEST.json` 处中断时驱动判 complete，而清单文件不在（见核对表第 13 项）。这是 CL787 已记录的行为；走查 r4 要把“完成记录在、清单缺失 → complete”写成一行，并写明下游读取者靠什么发现清单缺失。

## 5 TALLY

- 本轮无新错。

```claims
C01 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP13_CL739.md | d82bf5018deeac27493ca019a3e1cb5a09d4c6bbed58d1e2e4d33aabe74f11de
C02 | sha | T5\cl787_cl739_gate_supp12\PROMPT_CL739_r2_SUPPLEMENT_13_RECORD_R3.md | 37172d01251ee48529919cece3f70962db4f5276f3a2e81b58ac8aa9dbf5e3ba
C03 | sha | T5\cl787_cl739_gate_supp12\RULING_SUPP13_STOP_LINEREFS.md | 28f4148a3617989448401ad6e05c8754dd48d7277140a0732331854072258a38
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | c3e931b0b71f4b2d96143664dbcbe7489ee33ae943fd49831ad03e9e7de58d5c
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r2.md | 0e4c5fd107a50551ffb35d8039b69755209e52b07398fea9c35b78dd5b8ff832
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\supp13\records\FREEZE_RECORD_v1_3_r3_vs_r2.diff | a82bfec4afef55fb78207fa375ed102e223900b1280b5ea26845bd6d000afef6
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3.md | 8a1c184de41084ff45b148ae89246b21a2f9ec5125af566fce270ee8342a7449
C08 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | 6 | contains "cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839"
C09 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 443 | contains "atomic_output(os.path.join(a.out, 'DONE.json'))"
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 451 | contains "'MANIFEST.json'"
C12 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 49 | contains "S07_TIMEOUT_S = 3600"
C13 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\tests_supp11.log | bd0ca9bd6dbc4f6234c1ff2da5324b08e93d6f4634a3ec704407fede56241b1d
C14 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | 255 | contains "2.24 s"
C15 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\faults.log | 3fa746d41cdf5dcf29110974ed6c1dce334e81fc68992adee5b0e07f61128418
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3294_10.4.42.241\stdout.txt | 316cf6e134da676313dfc4911eb5575d57dc5e5ea9261435f29f059fb47dbc30
C17 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\supp13\remote\s13_watchdog_ps.sh | b746ba5cd2ee83204e2fe8b7a103b529c016ca10c8bdb324b9cbc69333cb3dd1
C18 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\supp13\records\scan_session_supp13.md | 0642e4ffb5b456e1429fbb3bb4373a389579c0e56d51645d266d3febf1173b98
```
