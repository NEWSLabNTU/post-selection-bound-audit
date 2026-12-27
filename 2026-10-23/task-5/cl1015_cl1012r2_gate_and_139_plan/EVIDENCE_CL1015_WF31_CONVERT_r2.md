# EVIDENCE CL1015：转换阶段将来要用、只在运行时产生的证据（r2）[C01]

Tier 2 - 判错的代价是转换跑完后，访问结账或拟合授权所需的证据没有留下，只能靠推断；恢复途径：本件列出每项由哪行代码写下，开跑前核过 [N01]。
Action: none
写于 2026-12-11 16:58，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

**替代关系：** 本件取代原 EVIDENCE 的转换部分 [C02]。

| 用于 | 证据 | 由谁写下 | 只在何时存在 | 怎么核 | 状态 |
|---|---|---|---|---|---|
| 访问结账：每颗的首次打开时刻 [C03] | stdout.ts.log 里带时间戳的 WF31_ACTUAL_SCORE_OPEN 行 | 打开 WINDOWS.jsonl 后、读字节前打印 [C04]；worker 给每行加时间戳 [C05] | 运行时写入，文件保留 | 交付时逐颗摘出 | 运行自留 [N01] |
| 访问结账：起止、返回码、首条报错 [C03] | 运行目录里的 EXIT.json | worker 的 finally 段 [C06] | 运行结束时 | 交付时读出；失败原因以 stdout.ts.log 为准 | 运行自留 [N01] |
| 访问结账：哪颗开始、哪颗打开、哪颗完成 | WF31_PROJECT_BEGIN、首次打开标记与转换回执三者对照 | 入口第 146 行打印开始标记 [C07] | 同上 | 执行方按颗列表 | 运行自留 [N01] |
| 预留与运行用的是同一份访问记录 | 运行目录里的 ACCESS_LOG_SNAPSHOT.bin，及其摘要行 | worker 复制快照并核两边摘要 [C08] | 运行时 | 交付时报摘要，须等于授权里的值 [C09] | 运行自留 [N01] |
| 跑的是清单里的代码 | WF31_RUNTIME_CHECKED 行 | 清单核验 [C10] | 运行时 | 须为 47 项与清单摘要 [C11] | 运行自留 [N01] |
| 拟合授权要绑的组装表头 | CONVERSION_RECEIPT.json | 入口第 164 行 [C12] | 转换完成时 | 拟合放行时我读 | 运行自留 [N01] |
| 内存峰值 | 无 | 没有任何条款要求，代码也不写 | — | — | 不需要；V5 的前提用文件大小代替 [N01] |

```claims
C01 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\GATE_CL1015_CL1012_R2_CPU_REHEARSAL.md | 9e2764633e01fa160008e47de38e0d02333cea55f25daa245596db522bdad494
C02 | sha | T5\cl1012_wf31_round1_prelaunch\EVIDENCE_CL1012_WF31_ROUND1_20261211.md | e142f92a8df76acc136179adcea673b956b48217cc84629236f3704c3b63bc01
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1012_r2.md | 5b96470fb17339ffffaf9553b9e82516199d298447c8b706a0215bc7e35a8cb4
C04 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\score_store_r4.py | 37 | contains "WF31_ACTUAL_SCORE_OPEN"
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 70 | contains "print(now(),row,file=log,flush=True)"
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 100 | contains "json_write(jobdir/'EXIT.json'"
C07 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 146 | contains "WF31_PROJECT_BEGIN"
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 79 | contains "with copy.open('xb') as f:"
C09 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\AUTHORITY_CL1015_WF31_CONVERT.json | cff8604498bb01559b51e817b2278914335e5b619a12c2674a655e51582ca208
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 40 | contains "print('WF31_RUNTIME_CHECKED',count,h,flush=True)"
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\CL1012_RUNTIME_SHA256.txt | cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49
C12 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 164 | contains "CONVERSION_RECEIPT.json"
N01 | nocode | coordinator's evidence inventory for the convert stage
```
