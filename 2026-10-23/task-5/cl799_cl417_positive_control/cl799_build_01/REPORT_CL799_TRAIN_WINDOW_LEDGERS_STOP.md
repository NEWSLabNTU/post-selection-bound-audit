# CL799 训练窗口台账启动前停止报告

级别 2 - 边界动作错配会污染两臂的整份训练台账，启动前修订派发可以保全正式件和卡时。
Action: run
写于 2026-11-30 12:27，采用 `cl635_skills_release_active` 核对纪律 v4。[C01]

**结论 STOP，P4 动作集合冲突。241 与 243 未启动。** 新清单、cache、两臂台账、T1 和数值自检均未运行。下表车日、录制、窗口数为脚本从原始 243 #3242 回执提取的历史参照。[C02][C03][C04]

| 块 | 参照车日 | 参照录制 | 参照窗口 | 本轮动作数 | T1 与数值自检 |
| --- | ---: | ---: | ---: | --- | --- |
| X | 19 | 57 | 6,270 | 未产生 | 未运行 |
| Y | 20 | 69 | 6,670 | 未产生 | 未运行 |

本轮本机 CPU 预核使用 Python 3.9.13、NumPy 2.0.2。台北采样 12:23:00，本地预核按 P4 冲突返回 rc=2。写入仅在 `cl799_build_01/`，零远端发送与卡时。本报告供正对照的窗口台账口径裁定。[C03][C05][C06]

## 证据和裁定点

1. 派发与 CLAIMS 摘要相符，原回执末行为 `RESULT: PASS`。本轮预核通过所有命名 SHA 和行引用。CL131 原 `tools_sha256()` 算出的工具包摘要与绑定值相同，完整摘要见原始输出的 `PACKAGE` 行。[C02][C03][C06][C07][C16]

2. 派发 P4 对 N≤14 要求 S0，删除与替换均为空。原 `ledger.py:35` 委托 `semantics.py:28` 枚举动作。`semantics.py:32` 先为全部已占非自车槽位列出删除，候选存在才列替换。`ledger.py:79` 用该列表推理。直接调用同包 `ledger.actions_for()`，同一规范下 N=3 和 N=14 的纯合成窗口出现额外删除。N=0、N=15 与 P4 一致。[C02][C03][C08][C09][C10][C11]

| 合成 N / L | P4 要求 S0 / 删除 / 替换 | 原函数返回 |
| --- | --- | --- |
| 0 / 0 | 1 / 0 / 0 | 1 / 0 / 0 |
| 3 / 0 | 1 / 0 / 0 | 1 / 3 / 0 |
| 14 / 0 | 1 / 0 / 0 | 1 / 14 / 0 |
| 15 / 1 | 1 / 14 / 14 | 1 / 14 / 14 |

3. 启动前需裁定 N≤14 时原始台账应保留哪些动作。代码预核确证工具行为，本轮缺少真实窗口的 N 分布与训练清单逐键核对。P1 只读取参照，P2、P3、P5、P6 待执行。P7 在本地预核中未打开训练 H5 或场景文件，未访问 dev、确认、封存、留出资产，未计算误差。未改 CL131 工具、r4 判据或训练清单。[C02][C03][C06][C12][C13]

## 验收计划和前提

预核计划 `PREFLIGHT_CL799.md` 的 SHA-256 为 `8af985fbac0cd36036e6387e44fbf43ef01dfdbe53d3ab166ca9e2db54c2fb98`。在台北 12:23:00.125 先记录计划和脚本摘要。各正式阶段及其反例的未运行状态见计划和上表。[C05][C06][C12][C14]

| 分类 | 读取或执行 | 支撑结论 |
| --- | --- | --- |
| 前提 | CL799 派发、相邻回执、核对纪律、r2 修订稿与 #3242 历史原始记录。[C01][C02][C03][C04][C07] | 1、3。授权、停止条件和参照计数。 |
| 前提 | 原 `ledger.py`、`semantics.py` 和工具包完整摘要，及本机原始四行 P4 输出。[C03][C08][C09][C10][C11] | 2。工具行为与 P4 冲突。 |
| 背景 | r4 脚本、既有 A2/A3 与 A4 脚本、CL770 原交付、冻结设计。本次逐件绑定，未调用服务器入口。[C03][C06] | 正式阶段的依赖与边界。 |
| 工具 | 本地 `verify_cl799_preflight.py` 与台北时间、执行参数、退出码。Codex 工具项快照和本地扫描。[C03][C05][C06][C13][C15] | 1–3 与写入范围。 |

缺件：按停止条件，本轮无新真实窗口清单及摘要、cache 头、两臂台账头、前后 A0 与数值自检回执。暂缺真实 N 分布。另一个精确源码路径 `actions.py` 的读取返回文件不存在。实际依赖以原文件的 `semantics` 导入为准。[C03][C08][C10][C13]

## 范围和写入记录

`records/scope_codex_operations.json` 取自本 Codex 回合实际工具项，同时包含本回合独立执行的 CL770 02b 操作。`records/scope_codex_scan.txt` 保留扫描原件。未发现删除、远端命令或截断项。子进程写入通过对应脚本和回执补核。CL799 的写入包括预核脚本、预核计划、`records/` 预核与审计记录、报告、报告门禁和 `SHA256SUMS.txt`。审计导出、报告和摘要清单在取样后写入。首版报告门禁因包摘要的引证类型退回。首版报告和回执均保留，包摘要现在由原输出断言绑定。[C03][C05][C06][C12][C13][C15][C16]

```claims
C01 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | cl799_cl417_positive_control/DISPATCH_CL799_TRAIN_WINDOW_LEDGERS_20261130.md | 3a564d3803b1d0afbb85440ed72fea9fcdc606cc2d0b2118554922d2d887dce2
C03 | sha | cl799_cl417_positive_control/cl799_build_01/records/preflight.stdout.txt | 88d079b1069bc47f63ed40b67e37bb836165f8eaa5119fd258331d03f1094575
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3242_10.4.42.243/stdout.txt | 3a93b5c0d7a9ab26a292fced09df77de0b9d08f417d02f673ef74a21b3d6f466
C05 | sha | cl799_cl417_positive_control/cl799_build_01/records/preflight.meta.json | 357391b724ae96d8cacfbbb9755efb0bf84c2ba3c4752f5b20067d0c3afedcc8
C06 | exec | cl799_cl417_positive_control/cl799_build_01/verify_cl799_preflight.py | 98c68d3b2c5ae58e200f85c832cf2dd470adbe66a93fc3e483b041525c2899dd
C07 | sha | cl799_cl417_positive_control/CLAIMS_DISPATCH_CL799_TRAIN_WINDOW_LEDGERS_20261130.txt | 093a170127898ed9490e34bab99328e3d8486f4b2df0c1a3eedf0c1b136de00f
C08 | line | cl131_post_seed2_tools/tools/cl131/ledger.py | 35 | contains "return S.enumerate_actions(meta['slot_ids'], meta['cand_ids'])"
C09 | line | cl131_post_seed2_tools/tools/cl131/semantics.py | 32 | contains "acts += [(A_DEL, o, -1) for o in range(1, nv)]"
C10 | sha | cl131_post_seed2_tools/tools/cl131/semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C11 | line | cl131_post_seed2_tools/tools/cl131/ledger.py | 79 | contains "acts = actions_for(meta)"
C12 | sha | cl799_cl417_positive_control/cl799_build_01/PREFLIGHT_CL799.md | 8af985fbac0cd36036e6387e44fbf43ef01dfdbe53d3ab166ca9e2db54c2fb98
C13 | sha | cl799_cl417_positive_control/cl799_build_01/records/scope_codex_operations.json | 6dc4e01ca0b292fd11f84569ca26a00d98e324af9feaca96ec46e29b68c49b16
C14 | sha | cl799_cl417_positive_control/cl799_build_01/records/00_pre_run.json | b2078381acc4d2c28b18eb846b31c325d3adf5344208d02823eb4564c226772e
C15 | sha | cl799_cl417_positive_control/cl799_build_01/records/scope_codex_scan.txt | 235303e056bd44876836787a043cd06038ac72a73b247b97f99bf715ea8b7fcd
C16 | output | cl799_cl417_positive_control/cl799_build_01/records/preflight.stdout.txt | regex ^PACKAGE observed=914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26 expected=914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26$ | exactly 1
```
