# CL v0.98 CSHA 脱离作业工具：本地开发报告

状态：**可审查的本地候选。** 这部分工作没有连接服务器，没有部署，没有算过服务器上任何文件的摘要。启动和状态读取都未批准。交付后停。

依据：`APPROVAL_NOTE_CL_v0_98_CSHA_T8_local.md`（7e6b8e75…）、`RULINGS_2026-11-02_1034_dual_dev_approval.md`（0b90fcd5…）第②项、`PROMPT_CL_v0_98_CSHA_detached_local_DRAFT.md`（a20506fe…）、`BATCH_COUNT_AUDIT_v1_1.md`（e99ca3d4…）。开工前四个文件都按完整 SHA 核过。优先级：10:34 原文 > 提示；提示里的 ①v1 一律按 v1.1。

## 0. 修订 r1

依据：`APPROVAL_NOTE_CL_v0_98_CSHA_r1_file_list.md`。旧交付 `tpack_csha\` 原样保留，它的 stdin（c9646c9c…）作废。

- **目标从 32 个变成 52 个：** 20 个 `file_list.pkl` 进作业，不进启动 SSH。
- **20 个都查到了登记大小，缺失 0 个。** 所以你说的统一上限和“大小未经登记的当前读取值”这次都用不上，我也没有写这条分支。来源逐批见读写清单第 1.1 节。
- **整组读取硬限：** 395,305,635,457 B。
- **`job_csha.py`、`remote_csha_start.py` 字节不变，** 变的是 payload 里的目标表，所以启动 stdin 变了。状态读取的 stdin 不变。
- **更正我之前的两句话：** “大小本地不全”不对，我第一遍搜索漏了轮询 `products` 里 `[名字, 大小]` 这种形式；“SHA 本地只有 0007”也不全，0008 也有 v0.72 读到的记录（8fd43d55…）。合计是 357,177,441 B，不是我说的约 370 MB。

新绑定：

| 项 | 值 |
|---|---|
| 启动 stdin | `d8b42921c52d07e86dfb9208048f00997feff3ba0b9e8d171e00d5c5c6af9336`（行 `批准 CL v0.98：CSHA 脱离作业启动`） |
| 状态读取 stdin | `baead50dda170e935f21692d4641892eb1fbbfb9813203e3311ced9d0b50a35f`（未变，行 `批准 CL v0.98：CSHA 状态读取`） |

清单见 `DELIVERY_MANIFEST_CSHA.sha256`，差异见 `DIFF_csha_to_cshar1.diff`。

## 1. 需要你看的一件事

**没有限速。** 串行就是全部的让度措施，约 395 GB 会占磁盘带宽、冲页缓存。提示写“不另加监控”，所以我也没加 `ionice`。

## 2. 10:34 第②项的落实

| 要求 | 怎么做的 | 测试 |
|---|---|---|
| 任一异常停止整组，不打开下一个目标 | `stopped_anomaly`；下一个目标设为不可读来证明没被打开 | 路径缺失、变小、变大、读错误、符号链接、目录、路径上有符号链接，读中 mtime、变大、变小、替换、删除，共 12 种 |
| 保存当前证据、写失败终态 | 结果行含读前读后 stat、已读字节、原因；作废摘要在 `voided_sha256` | 同上 |
| 已完成摘要保留，不写成整组通过 | 只有 `completed` 的 `group_passed` 是 true；状态判定另要求行数齐全且全是 `read` | 每种异常都查；短文件、异常行、非 TERMINAL 三个反例 |
| 提示里“异常后继续”改掉 | 已改；变异 “anomaly goes on” 五条都被拦住 | 变异 |
| 取消“＋1%”，每个文件按登记大小设读取硬限 | `read(min(CHUNK, size - done))` | 文件在读中变大时已读字节仍等于登记值；变异“reads past the limit”被拦住 |
| 合计 394,948,458,016 B | 从 ① v1.1 解析，与裁定值断言相等；作业硬限等于它 | 总数不符拒绝；变异“the old one per cent back”被拦住 |
| 回执等小文件另列 | 16 份回执，每份 1 MiB，合计 16 MiB，启动 SSH 读，作业不读 | 不符、缺失、超限都不启动 |
| 限制的是实际读取字节，不是允许大小浮动 | 大小不等就不打开 | `size_mismatch` 反例 |
| 沿用启动身份、终态、状态读取机制 | 启动脚本由 T7 派生（差异见 `tpack_csha\DIFF_t7r1_to_csha.diff`）；状态读取的远端脚本就是 T7 那份，字节不变 | 夹具走真实脚本 |
| 未知状态不触发第二次启动 | 本机 attempt 目录退出码 4；服务器部署目录已存在就拒绝 | 超时、255、无 `done` 行后再跑；进程被杀后再启动 |
| 作业内部时限和外部等待分开 | 申请第 3 节分开写；内部 86,400 秒，外部候选 90,000 秒 | 到限在文件之间、在读中两种；到限后进程确实退出 |
| 部署、日志、结果的写域和上限分别列齐 | `READ_WRITE_LIST_CSHA.md` 第 2 节 | 内核 `RLIMIT_FSIZE`，低限制下测过 |
| 账本规则 | 申请第 5 节 | — |
| 0003 锁定 r2 | 路径来自表；旧根不在任何清单；`read_audit` 拒绝旧根 | 旧根同大小不同内容且不可读，摘要是 r2 的 |

## 3. 我替你定的细节

这些没有写在裁定里，我选了偏保守的做法。不同意可以改：

- **启动时先 lstat 32 个目标。** 这样缺文件时不会先部署、跑几小时再停。只 lstat，不打开。
- **启动时核 16 个根的账本行：** token 相符的恰好一行，状态 `COMMITTED`，`output_root` 等于采纳根。提示只写了“账本 status 存活”，我加了这条，因为“身份/路径对不上采纳根登记”在草稿里就是整组停止。
- **有 ACTIVE 就不启动：** 沿用 T7。这张表里任何阶段的 ACTIVE 都算。
- **`ctime` 也算变化：** 改权限也会触发。
- **读回也比路径和句柄两次：** 替换和删除都能看到。
- **`nvidia-smi` 仍跑一次：** 提示写“不查卡”，历次服务器脚本的常规是开头先跑一次，我只记录，不用它判断。
- **外部等待上限 90,000 秒是我提的值，** 申请里标了。

## 4. 实际跑的测试（全部在最终脚本上）

| 范围 | 结果 | 文件 |
|---|---|---|
| 远端夹具（WSL 私有 tmpfs；真实的启动、作业、状态脚本，替身账本和 `nvidia-smi`） | 562 项，0 失败，约 28 秒 | `test_results\remote_fixture_tests.json` |
| 本地（读取集解析、大小来源、runner 固定顺序、token 扫描、取值） | 92 项，0 失败 | `test_results\runner_tests.json` |
| 变异 | 69 条全部拦住，对照组干净。第一轮 2 条没拦住（大小来源的 r2 检查和 0001 两处比对），补测试后拦住 | `test_results\mutation.json`、`mutation_second.json` |

**测试抓到的一个真问题：** 第一遍夹具里，状态判定遇到写了半截的结果行会抛异常、丢掉整个判定。写到上限，或读取恰好碰上写入，都会出现半截行。改成把这行记为 `unparsable_line`，算不通过。

**实际的回执大小：** 本地 12 份副本最大 79,837 B；0002–0005 的大小本地没有，只有 SHA。

**没有测到的：** “打开的文件就是刚才看的文件”这个分支，夹具造不出 lstat 和 open 之间的时序。

**测试的边界：** 夹具里大文件是稀疏文件，真实磁盘的速度、错误形式、账本行内容都没有验证。

## 5. 本地列示（不带 `--confirmed`）

| 工具 | stdin | 结果 |
|---|---|---|
| `run_csha.py` | `d8b42921c52d07e86dfb9208048f00997feff3ba0b9e8d171e00d5c5c6af9336` | 退出码 5，6 项绑定相符 |
| `run_csha_status.py` | `baead50dda170e935f21692d4641892eb1fbbfb9813203e3311ced9d0b50a35f` | 退出码 5，3 项绑定相符 |

没有 SSH，没有 attempt 目录。工具只在 `evidence\local_scan\` 写了两份本机扫描记录。列示输出：`test_results\listing_start.txt`、`listing_status.txt`。

## 6. 交付物

工具 `job_csha.py`、`remote_csha_start.py`、`run_csha.py`、`run_csha_status.py`、`set_stdin_sha.py`；测试 `tests\`；差异 `DIFF_csha_to_cshar1.diff`（与 T7 的差异在 `tpack_csha\DIFF_t7r1_to_csha.diff`）；`READ_WRITE_LIST_CSHA.md`；`CSHA_EXECUTION_REQUEST_DRAFT.md`；`FINAL_SHA_CSHA.txt`；`DELIVERY_MANIFEST_CSHA.sha256`。旧交付没有动。

结果去向：所得摘要标“本次当前读取的登记值”，进冻结候选版前要先过申请第 5 节的待批准项 A（你已确认保持待批准）。本工具不签冻结。
