# Recording 0 辅助树最小只读补证

结论：已定位到提交后 `.runtime/tmp` 目录元数据变化，但**不能恢复原缺失/变化辅助文件的具体相对路径及原字节/hash/mtime**。原提交没有这类逐文件证据，整树总量和整树哈希无法反演它。index-only 仍暂停；未放宽 C 检查。

## 当前可证

- 原提交：937,721,856 B；当前：937,713,664 B；差 8,192 B。
- 原整树 SHA `153e6d76ec5f51b11248f7184b372a5d1b0a68eaad713ed8404497abe3c0848f`。
- v0.34 实测整树 SHA `afa2b0fe28684895d55c2640b39e70072b77267ca55abf2051a1ab0f0d5f472c`。本轮未重算整树哈希，也未读取任何场景内容。
- recording manifest `published` 只登记 213 个场景的身份、export_name、scenario_id、SHA；没有辅助文件列表/大小/hash/mtime，也没有 summary/mapping 的提交时单文件哈希。ledger artifact 保存整树哈希、总分配量；commit event 保存 token、artifact ID 和总量，不保存逐文件清单。
- 当前 summary、mapping、production_manifest 的 SHA 与 v0.33 **退出后**观测值一致；不能把该基线误称为提交时逐文件快照。
- ledger 在三个 metadata 写入后记录的分配量增量分别是 1,454,080／12,288／69,632 B，恰与当前这三个文件的分配量一致。这只是分配增量吻合，不证明提交时内容 SHA 相等。

## 当前四个非场景文件（原对应字段未登记）

| 相对路径 | logical B | allocated B | 当前 mtime (+08) | 当前 SHA-256 |
|---|---:|---:|---|---|
| `.runtime/mpl/fontlist-v390.json` | 734,729 | 737,280 | 2026-10-24T19:23:08.150781+08:00 | `a72a00a60481f08fc6a826bbd50c943f8f4fc1911e3f6e58620b76051856e9f6` |
| `dataset_mapping.pkl` | 8,546 | 12,288 | 2026-10-24T19:25:55.291784+08:00 | `106cbf8fb70c70e4e2b26247e5a7ee91ab76d5de3e93cf8e11e78e482777c96a` |
| `dataset_summary.pkl` | 1,452,548 | 1,454,080 | 2026-10-24T19:25:55.182784+08:00 | `7d5ce5e4e1a49e327e6753e153fa127cd6fac7f9be0db4569d1b872953047620` |
| `production_manifest.json` | 65,759 | 69,632 | 2026-10-24T19:25:55.399784+08:00 | `f848eb1c0a53e5aa49aa59cf5208b04a30089bfa6c697bd6b124408f1e4a2424` |

所有目录的 inode、logical/allocated、mtime/ctime 以及当前文件读取前后 stat 稳定性见 `REC0_AUX_METADATA.json`。`.runtime/tmp` 当前为空；其当前分配为 4096 B。不能从“空目录+8192 差额”推造先前的文件名、数量或大小。

## 时间线（均服务器时钟，未混用本机取证时钟）

1. 19:23:02.944344：rec0 reservation created。
2. 19:23:08.150781：当前 fontlist 的 mtime/ctime，早于 commit。
3. 19:25:55.182784～19:25:55.399784：当前 summary/mapping/manifest 的 mtime，早于 commit。
4. 19:25:55.911494：rec0 COMMITTED（event 39827）。
5. 20:09:58.348830：`.runtime/tmp` 当前 mtime/ctime，比 commit 晚约 2642.437336 秒。
6. 20:10:12.160649：dispatcher exit_code=1 的记录时间，比 tmp 目录变化晚约 13.811820 秒。

该目录变化时序与退出阶段清理的假说相容，但日志无 `TemporaryDirectory/ResourceWarning/cleanup/remote_module/tmp` 文件动作匹配，现有源码也未记录逐项辅助文件删除时间，因此不能断言具体清理动作或责任进程。mtime 是文件系统元数据，不是文件操作审计日志，也不证明持续无修改。

rec0 现存事件为 created 1 条、write_authorized 434 条、committed 1 条；该 task 的 commit 后事件 0 条。账本没有新事件不等于文件系统没有变化。

## 给 C 的契约证据与缺口

可提供：原完整 commit/row/artifact/event 绑定、当前 4 个非场景文件及 7 个目录元数据、v0.33 213/3532 个发布场景逐文件 SHA、当前 metadata 的已验证语义与顺序。不可提供：提交时辅助文件逐文件清单和文件动作日志。因此无法做严格的原辅助树逐路径 diff；不能把场景 SHA 完整代替辅助树一致，不能仅把 allocated equality 改成 <=。

是否采用新的显式可复用内容绑定，须由根/C 决定并在隔离环境验收。本轮不新写恢复入口、不运行测试、不改 C、生产代码/计划/账本/HELD；v0.34 四道预算硬闸草案原样保留，生产仍未批准。
