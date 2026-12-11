# D v0.36：提交后首 recording 辅助树变化的范围

## 已证实结果

先核已结束的真实两-recording 微批，没有新转换。首 recording 少 8192 B 且整树 SHA 不同；第二 recording 的占用及整树 SHA 均相同。随后按批准的条件，仅核生产批 2–5 各第一个 recording，全部出现相同的 8192 B 差额与整树 SHA 不同。批 6 不重新读取场景内容，只补当前辅助元数据。

| 范围 | 原提交 B | 当前 allocated B | 差额 B | 整树 SHA |
|---|---:|---:|---:|---|
| isolated-tiny-01/rec0 | 3,518,464 | 3,510,272 | 8,192 | 不同 |
| isolated-tiny-01/rec1 | 4,493,312 | 4,493,312 | 0 | 相同 |
| train-s02-batch-0002/rec0 | 188,387,328 | 188,379,136 | 8,192 | 不同 |
| train-s02-batch-0003/rec0 | 182,546,432 | 182,538,240 | 8,192 | 不同 |
| train-s02-batch-0004/rec0 | 112,422,912 | 112,414,720 | 8,192 | 不同 |
| train-s02-batch-0005/rec0 | 137,441,280 | 137,433,088 | 8,192 | 不同 |
| train-s02-batch-0006/rec0 | 937,721,856 | 937,713,664 | 8,192 | 未重算（v0.34已不同） |

这证明并非仅 batch6 个别提交存在“退出后整树不再等于提交值”。v0.34 普通 CLI 转换/索引完成的 PASS 仍属实，但不能延伸为源 recording 整树在进程退出后保持不可变。

## 相同的辅助目录时间模式

每个变化根的当前非场景文件/目录中，ctime 晚于 artifact.committed_unix_ns 的候选**只有 `.runtime/tmp` 目录**。该目录当前 logical=allocated=4096 B、为空。不存在可指认的原被删除文件；目录 ctime/mtime 是元数据变化证据，不是具体文件内容写入或删除的审计证据。

| 范围 | artifact 提交时间（服务器 +08） | `.runtime/tmp` 当前 ctime=mtime（服务器 +08） |
|---|---|---|
| isolated-tiny-01/rec0 | 2026-10-24T21:41:25.493900+08:00 | 2026-10-24T21:41:31.004925+08:00 |
| train-s02-batch-0002/rec0 | 2026-10-24T16:15:56.064390+08:00 | 2026-10-24T16:54:54.870626+08:00 |
| train-s02-batch-0003/rec0 | 2026-10-24T16:58:01.269140+08:00 | 2026-10-24T17:47:56.675682+08:00 |
| train-s02-batch-0004/rec0 | 2026-10-24T17:57:03.008873+08:00 | 2026-10-24T18:44:10.196740+08:00 |
| train-s02-batch-0005/rec0 | 2026-10-24T18:47:26.343456+08:00 | 2026-10-24T19:21:59.930780+08:00 |
| train-s02-batch-0006/rec0 | 2026-10-24T19:25:55.911467+08:00 | 2026-10-24T20:09:58.348830+08:00 |

时间比较全部使用服务器纳秒时间；不把本机取证时间混入提交/目录时序。原始 capture 另存本机起止时间。本轮未调整时钟。

## 与实际代码路径的对应

1. 实际 v1.8 `production_entry.py:32–40` 把 TMPDIR/TMP/TEMP、XDG_CACHE_HOME、MPLCONFIGDIR、NUMBA_CACHE_DIR 放入当前 recording 的 `.runtime`。第 100–113 行先设置它们，再调用真实 converter，提交将 `.runtime` 包含在同一树。
2. 实际 `recording_dispatcher.py` 在一个进程顺序调用 `convert_scenarios()`；每 recording 后只 `os.environ.clear(); os.environ.update(saved_env)`，没有重建解释器或卸载已导入模块。
3. 同一 deployed Python 3.9 的 `tempfile.py:298–310` 使用模块级 `tempdir` 缓存；首次为空才 `_get_default_tempdir()`，以后直接返回。只恢复环境变量不能重置这个缓存。本次只读取该源文件，没有调用 gettempdir 或生成临时文件。

因此，代码确实容许首 recording 初始化的临时路径/模块状态跨 recording 延续。实测“首个变化、第二个稳定、多个批次首个重复变化”与该机制相容，是比单次目录 mtime 更强的支持证据；**仍未证明当时哪个模块调用了它、原临时文件是什么或由哪个回调清理**，不能升级为完整因果证明。

## C 可用证据及仍缺项

`SERVER_EVIDENCE.jsonl` 包含每个受检根的完整原/current整树 SHA、总占用、非场景文件逐路径 logical/allocated/SHA/mtime/ctime、当前目录列表、原提交纳秒时间及实际代码行/完整 SHA。批 2–5 只各读首 recording 一次（96/47/59/91 场景），未扩成全批场景审计；隔离样本两场景各一次；批 6 场景内容读取为 0。

原提交不含辅助文件 per-file manifest，仍无法列出原消失/变化项的确切路径、原 logical/allocated/hash/mtime。现有证据不足以判定整个 8192 B 差额必然无害；也不能把发布场景 SHA 一致当作辅助文件一致。未据此修改 C 或 source guard。

index-only 继续暂停，等待根/C 明确安全复用绑定；没有生产写入、关闭 HELD、新转换、测试续跑、H5 或服务操作。v0.34 四道预算硬闸草案保持原哈希。
