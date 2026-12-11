# CL v0.98 T2–T6 v2：路径、读取上限、写域（提议，未批准）

与 `tpack\READ_WRITE_LIST_TPACK.md`（8788bc1f…）相同的部分不重复。路径简写同原清单，其中 `D` 改为 `P/code/task_CL98_entry_rev6_tpack`。

## 变化

| 项 | 上一版 | 这一版 |
|---|---|---|
| 部署目录 | `task_CL98_entry_rev5_tpack`（从未部署） | `task_CL98_entry_rev6_tpack`，须不存在 |
| 运行次数 | 11 | 10，去掉 `t5-config-change` |
| 预占合计 | 10.375 GiB | 9.75 GiB |
| 新增取回 | — | T3 的 `sample_manifest.jsonl`（有序键，约 5–6 MiB，上限 8 MiB） |
| 新增比对 | — | `cmp-t6-milestone`，只读 `t6-whole` 的步日志 |
| `cpu.py` 两份 | 文本查词 | 同样只读，不 import，改为解析语法树 |

预检读取、运行时读取、写入规则和「不做」清单都不变。服务器上不留计划内的 HELD；运行失败时的 hold 规则不变。
