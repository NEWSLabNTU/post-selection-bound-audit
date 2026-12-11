# G3b 执行申请（草稿，未批准）：一次只读取回

状态：DRAFT。须在 G3a 已尝试之后才能提出。批准行：`批准 CL v0.97：G3b 只读取回`。G3b 是预先设计的证据读取，不是对失败启动的重试。

## 绑定

- runner `run_g3b_read.py` 503639b1946b002f86fe075cb29e41ce4cb16d77e9c441e2d5b90d9a8e3c7327；公共部分 `runner_common_cl97.py` f57be496935d271b536ecf389de470912cb40b9ff58fe51724b27f298fa9661b
- 最终 stdin 061a80d27019176f90037c931ad4fe2d2b6ec0552fd23e3e1ca1f6a819636b52（94,137 B）。它不依赖 G3a 的运行结果，G3a 之后不需要改工具。
- 只读 `CTRL/acceptance/675f6a5dba724b13a7c382cb01884083/run-launcher-1793457600000000000` 这个指名目录，以及它旁边的 TOKEN 目录、唯一的 run 目录和本 token 的记录。不找「最新目录」。

## 一次 SSH 内做什么

先 `nvidia-smi`。服务器零写入：门脚本没有写入代码，token 扫描核对过。

| 状态 | 条件 | 动作 |
|---|---|---|
| `RUNNING` | 无退出记录，驱动的 PID、start_ticks、boot_id 都相符且不是僵尸 | 只读 launcher 目录。不碰 run 目录和产物 |
| `EXIT_RECORDED` | 记录完整，身份与 `launch_spec`、`started` 相符，驱动已不在 | 取回文件，读 `OUT` 树（只 stat）、`CODE`、RPC `status`、清单 |
| `UNKNOWN` | 记录缺失、残缺、身份矛盾、状态读不到，或 boot_id 或 wrapper 文件不符 | 只报告。驱动已不在时可取回证据文件，但不碰产物根，不能算通过 |

不重启、不清理、不干预。是否再读另批，不预设它一定在某个时间完成。再读的启动行是 `批准 CL v0.97：G3b 只读取回 第 02 次`，stdin 不变，证据另放。

## 取回上限（附言 76a7d1be）

`expected_set.json`、`verification.json` 各 64 MiB，最终报告 8 MiB，ACCEPTANCE 记录 2 MiB。超限或读取中变化记不完整，不发送内容，不据截断内容判通过。这些是取回上限，不是远端写入预算，也不代表预期体积。

**须确认的取值（我的提议）：** plan、外壳 stderr、回执、日志各 2 MiB；SSH 等待上限 7,200 s。超时、255 或结果不明记 `remote_completion_unknown` 后停。

## 本地判定

- **通过 = 驱动 rc 0 + 报告 PASS + 实际 ACCEPTANCE 内容与绑定相符，三者同时成立。**
- 按计划 §4.3 逐字段写 相符 / 不符 / 未取得。不写「已验收」，G4 另批。
- 本地再比对：身份与 G3a 回执是否相符；`acceptance`、`CTRL` 清单相对 G3a 的新增项是否超出预期（只登记）；实际字节合计（只登记）。
- 退出 0 还要求本次重读的树值等于 25a1e50d…；该项不改变三条件的认定。

## 之后

- 退出 0：可提 G4 申请。CL94 D0 须等取回证据后才能考虑。
- 退出 6、7、8：报告后停，等你裁定。不重启、不清理。
