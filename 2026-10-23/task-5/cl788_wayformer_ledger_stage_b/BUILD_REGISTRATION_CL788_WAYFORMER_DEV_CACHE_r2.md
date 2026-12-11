# Wayformer 开发集历史缓存构建登记（构建，非读取）

Tier 1 - 登记写错会让一次开发 H5 打开的记账不完整；可在构建前改正，构建本身可重做，不读任何标签。
Action: approve [cl788_wayformer_ledger_stage_b/code/project_r2.py]
写于 2026-11-30 10:36，CL779 审查会话（skills 发布 `T5\cl635_skills_release_active`）。由审查方起草，负责人签字后生效；签字记录另存，不写进本文件。

## 1 登记事项

1. **事件名：** `Wayformer development cache build, no label read`，与构建入口核对的事件串相同 [C01][C02]。
2. **主机与输入：** 241。开发 H5 的路径、字节数与 SHA-256 取自生产绑定的 `dev.h5` 与 `dev.h5_bytes`，并与 CL447 补充 14 的记录相同 [C03][C04]。
3. **从 H5 读的字段：** 构建代码的白名单 `WHITELIST`，即历史与地图字段加 `scenario_id`、`center_objects_id` [C05]。白名单外的字段不读；入口在打开前后核 H5 的字节身份 [C06]。
4. **同时打开的第二类源文件（须在此写明）：** 构建按原生路径从生产绑定的 `scenario_root` 读 ScenarioNet 场景 pickle，整份场景记录（含未来轨迹）会先进入进程内存，随后只取过去帧、丢弃原记录 [C07]。未来轨迹不写盘、不进缓存、不打印。场景文件按清单摘要逐个核对 [C03]。
5. **范围（两次构建，各一条记录）：**
   - (a) 演练：`REHEARSAL_WINDOWS_CL788.json` 的四窗，`scope = rehearsal` [C08]。
   - (b) 全量：冻结的 dev 窗口清单原序，`scope = full`。只在 (a) 的缓存经 `transfer`、`receive`、`input_check`（演练范围）三步通过之后开始；GPU 步骤是否已跑不影响 (b)。
6. **输出去向：** 只有无标签的缓存分片、INDEX 与回执可以离开 241；H5 与场景 pickle 留在 241。
7. **记账：** 每次构建在打开 H5 之前，由执行方按既有做法在开发集访问日志追加一行“build, not a read”，写明本登记与签字记录的 SHA-256、范围与时间；关闭后补写结束时间与缓存回执 SHA-256。审查方不打开该日志。
8. **构建记录 JSON：** 执行方据本登记与签字记录各生成一份 `build_log` JSON（字段照入口要求：event、host=241、h5_sha256、scope），并在 JSON 里写本登记与签字记录的 SHA-256；入口代码见 [C09]。

## 2 不在本登记内

账本前向、任何标签读取、F3 与已登记的开发集访问都不在本登记内，各按自己的门放行。

```claims
C01 | line | cl788_wayformer_ledger_stage_b/code/project_r2.py | 156 | contains "Wayformer development cache build, no label read"
C02 | sha | cl788_wayformer_ledger_stage_b/code/project_r2.py | a9acbaafcb6ff716f1a30e249df312608f829e6e964702b0a14affcb278a3b07
C03 | sha | cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json | d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac
C04 | line | cl447_wayformer_train_h5_build/REPORT_CL447_SUPPLEMENT_14.md | 15 | contains "50,936,357,525 B"
C05 | line | cl788_wayformer_ledger_stage_b/code/project_r2.py | 18 | contains "WHITELIST = T1_FIELDS + ('scenario_id', 'center_objects_id')"
C06 | line | cl788_wayformer_ledger_stage_b/code/project_r2.py | 200 | contains "H5 changed between identity check and projection"
C07 | line | cl788_wayformer_ledger_stage_b/code/project_r2.py | 192 | contains "history_only(record, PAST)"
C08 | sha | cl788_wayformer_ledger_stage_b/REHEARSAL_WINDOWS_CL788.json | b195fc983c699baa51929b288ad202fce57af5dc535507c5a2a664befd685053
C09 | exec | cl788_wayformer_ledger_stage_b/code/project_r2.py | a9acbaafcb6ff716f1a30e249df312608f829e6e964702b0a14affcb278a3b07
```
