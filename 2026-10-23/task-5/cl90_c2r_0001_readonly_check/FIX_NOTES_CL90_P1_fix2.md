# CL v0.90 P1 fix2 修正说明（逐条对应附言 2dc70fd2…）

**最终 stdin SHA：** `607087f1483259261265a16f218738fa5db30866bfe0c8ca2cea9d9bea39c40b`（`remote_c2r_0001_readonly_fix2.py`）。Runner `run_c2r_0001_readonly_fix2.py` ae3def295893001c7ddd61b30e9661fc5ed1abb29466b0d38408a5424ea5ab46 已绑定它，并新增绑定 fix2 附言。

夹具 533/533、runner 37/37、变异 43/43。未连接服务器，未登记 SSH 尝试（`evidence\check\` 不存在）。没有新增服务器取数项。

**执行依据：** fix2 附言优先；未改动的部分继续遵守 fix 附言（bcac418d…）、P1 附言（bde2403f…）和提示（fa3c3979…）。旧记忆文件不作依据。

| 附言事项 | 修法（行号指 fix2） | 夹具 |
|---|---|---|
| 1. 汇总误报完整 | 每个 `named_sha` 行带 `sha_state`、`incomplete_reason`、`bytes_read`。`named_hash_summary`（第 993 行）带 `incomplete`、`incomplete_reason_counts`、`listing_problem`；只有没有未完成项且清单完整，`complete` 才为 true | H1、H2、H3、H0；所有场景的通则 |
| 2. 读取循环无硬上限 | `safe_sha`（第 355 行）无缓冲读取；循环（第 370 行）最多读到打开前的大小；预算按实际 `bytes_read` 扣减，含没取得 SHA 的读取 | H3、H2 |
| 2. 增长、截断、读取失败不发布 | 读后 `fstat` 复核大小和 mtime，并核读到的字节数（第 380 行）；读取失败返回无 SHA 的行，保留已读字节数 | H3、H4、H2、H5 |
| 256 MiB 的范围 | 代码注释（第 75 行）、汇总字段 `bytes_cap_scope`、读取清单 §1 都写明：只属于产品点名文件哈希组，不是整份脚本的总预算 | 所有场景的通则 |
| 5,000 的范围 | 脚本说明和读取清单 §1 写明：清单输出 / 记录上限，不宣称全过程只枚举了 5,000 个名字 | — |

附言「其余取舍现在定下」的四项（socket 路径检查、inode 核对、账本行三态、命令缺失记 `read_failed`）和「发现链接就拒绝该项」都保持 fix1 的实现，未改动。

## 超出附言点名位置的改动

都在 diff 里。

1. **`read_capped` 也做读后复核（第 328 行）。** 附言点名的是 `safe_sha` 的循环，但「增长、截断或读取失败不得发布为完整文件 SHA」同样适用于回执、`checker_plan.json` 和配置，它们的全文 SHA 来自 `read_capped`。这里有变动时不算完整。这些读取本来就有各自的上限，所以这里只加复核，没有改上限。
2. **驱动 stdout 的两处判断改用 `cap_hit`。** 这是第 1 项的连带修改：「未完整」现在可能来自读取中变动，不再等于「从中间开始读」，继续用它会误删第一行。
3. **`item_errors` 计数。** `safe_sha` 现在把读取失败写成结果行而不是抛异常，所以 `item()` 补了计数，让 `done` 行的统计不变。

## 我定的两个语义

如不合适请告诉我；改动后 stdin SHA 会变。

- **产物根确认不存在时，汇总 `complete: true`**（`files_attempted` 为 0）。理由是没有应检查项，且「确认不存在」本身是完整结果。第 0001 批按现有证据有这个目录，所以实际不太会走到这里。
- **`checker_plan.json` 不计入哈希组汇总**，它有自己的 `complete`。附言说的是点名文件哈希组。

## 已知限制

- 读后复核之后发生的变动查不出来；mtime 精度以内的同大小改写也可能查不出。
- 夹具不证明服务器行为。
- fix1 说明里的风险保持不变，且按附言不再讨论：路径有一级是链接就拒绝该项，接受拿不到部分证据的代价。
- 第 0001 批 WRITE 的实际 cgroup：仍可能保留「覆盖未证」。

## 过程记录

- 第一轮变异检查 42/43。原因和处理见 `FIXTURE_RESULTS_fix2.md`。
- 执行中我多敲过一条无参数的 `make_diff.py`，它因缺参数报错退出，没有写文件。

## 越界登记

**本轮：** 我写的文件都在 cl90 内。没有写记忆目录，没有写 scratchpad。

- WSL 夹具用私有挂载命名空间里的内存 `/tmp`（沿用 `tests\wsl_private_tmpfs_fix1.sh`）；Windows 侧把 `TEMP` 指到 cl90 内的临时目录。
- 用过并已删除的 cl90 内临时项：`.work_fix2_draft\`、`.work_fix2_wintemp\`。
- **这轮没有用后台运行。** fix1 轮因后台运行在会话 `tasks\` 目录留下过两份输出；这轮把变异检查拆成三段前台调用，所以没有这类文件。

**旧版与外部写入偏差：** 保留 `FIX_NOTES_CL90_P1_fix1.md` 中的登记，没有删除或更新旧记忆文件。

## fix1 保留

`DELIVERY_MANIFEST_fix1.sha256`（e173a58c…）所列 105 个文件逐个复算，全部未变。`DELIVERY_MANIFEST.sha256`（99d297ed…）所列 35 个文件也未变。

五个既有证据目录：`evidence\old_evidence\AFTER_fix2.sha256` 的 SHA 见交付清单，内容与之前的快照相同（1e0d0ab9…）。

## 本轮交付

| 文件 | 内容 |
|---|---|
| `remote_c2r_0001_readonly_fix2.py` | fix2 远端脚本 |
| `run_c2r_0001_readonly_fix2.py` | fix2 runner |
| `READ_LIST_CL90_fix2.md` | 更新后的读取清单 |
| `DIFF_cl90_fix1_to_fix2.diff` | fix1 到 fix2 的 diff |
| `FIXTURE_RESULTS_fix2.md` | 夹具结果 |
| `DELIVERY_MANIFEST_fix2.sha256` | 新交付清单 |
| `FINAL_STDIN_SHA_fix2.txt` | 最终 stdin SHA |
| `tests\*_fix2.*`、`make_diff_fix2.py`、`evidence\local_tests_fix2\` | 测试与证据 |
