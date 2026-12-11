# CL788 补充 05 r2 · 全量缓存验收计划

Tier 1 - 构建记账与冻结窗口绑定错误需要重新裁定。复核签字及演练前提后执行全量缓存段。
Action: none

按补充 05 r2 和已签字的登记 (b) 执行。前置只读见 142 收尾和既有演练回执 [C01][C02][C03][C09][C10]。

| 性质 | 检查脚本与判据 | 通过例 | 单处变化拒绝例 |
| --- | --- | --- | --- |
| 构建释放与记账 [C01][C02][C03][C04][C05][C06] | `records/package_full_s05.py` 先绑定原演练 transfer、receive、input_check 的 rc 与缓存身份。登记脚本写一次 full 开始回执，`run_full_s05.py` 在启动入口前核签字、开始回执和 build_log 的 SHA-256。子进程退出后追加结束记录。 | 演练 3 步均通过且开始回执属于 full。 | 只把开始回执的 scope 改成 rehearsal。 |
| 全量历史构建 [C02][C05][C07][C08] | 已放行的 r5 入口调用原 `project_r2.py`。按冻结 dev 原序 2,915 窗，H5 白名单 12 项，按登记逐场景校验并只投影历史。 | 构建回执 pass，窗数 2,915，H5 和窗清单摘要一致。 | 只将构建回执的窗数减 1。 |
| 转运与接收 [C01][C05][C07] | r5 `transfer` 核 INDEX 和每分片，再封为 2,916 项 tar。PC 中继核 tar/两份回执原字节，142 `receive` 复核归档及分片身份。 | 一个 INDEX 与 2,915 个匹配分片。 | 只改一个归档成员的字节。 |
| 全量输入门 [C01][C05][C07][C11] | r5 `input_check` 调用已存 `prechecks_r2.py`，AutoBot 的 I4 type-7 切点复现 26/52，三档数 837/818/800，Wayformer 的总数/原覆盖/补齐为 2,915/2,132/783。逐窗压紧与动作计数照入口验收。 | 整个冻结窗口集及历史参考通过。 | 只改 AutoBot 参考的一处 `L`，令分档计数改变。 |

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md | dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c
C02 | sha | cl788_wayformer_ledger_stage_b/BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63
C03 | sha | cl788_wayformer_ledger_stage_b/SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md | 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4
C04 | sha | cl788_wayformer_ledger_stage_b/records/package_full_s05.py | aa9e9d5b934b52897ddd1d82ae392b6c0485c24b2cdad1b2c5c960f4ed901561
C05 | sha | cl788_wayformer_ledger_stage_b/records/run_full_s05.py | 22cf75867c7eafd7cda5c4d5700daa4d3f1ff4f2837d0fd3a774446c27a3150f
C06 | sha | cl788_wayformer_ledger_stage_b/records/append_rehearsal_build_log_r4.py | 325067d8af6b6ab2d93580a04bd844a907a67edb64383d6ed99662b664e90d0f
C07 | sha | cl788_wayformer_ledger_stage_b/code/run_stage_b_r5.py | 7b94d4234be7c28157375127fd7cfdd572abbfa7cbdbc5a1351979d6d2fca902
C08 | sha | cl788_wayformer_ledger_stage_b/code/project_r2.py | a9acbaafcb6ff716f1a30e249df312608f829e6e964702b0a14affcb278a3b07
C09 | sha | cl471_wayformer_training/remote/ssh142_log/0184_10.2.15.142/stdout.txt | e88290248dfb6094a76f8128605a227bea0764d30bf7ff5470183d36533419b2
C10 | sha | cl788_wayformer_ledger_stage_b/records/S05_READBACK_VERIFY_RAW.txt | 239108f5c8621603ecfd06429f25c198b7a9b2bfe8fbcd47d3859d4b47789393
C11 | line | cl788_wayformer_ledger_stage_b/records/REHEARSAL_R4_PACKAGE_RAW.txt | 3 | contains "AUTOBOT_TYPE7 [26, 52] [837, 818, 800]"
```
