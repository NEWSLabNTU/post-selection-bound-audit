VERDICT: PASS

Blocking 为 0，但有一个时间条件必须写进批准，见 non-blocking 1。这个 PASS 只允许准备全锁 policy 条目并向用户请求逐项批准。它不授权 control-upload、batch-extract、K、A4 或训练。

manifest 的 24 个文件路径、大小和 SHA 全部相符。`batch_sources` 我单独核对过，是 `e0a8c6af…61fd`。真实 policy 仍是 `3344ab2e…7adb`，没有 a0b01 条目。

## 分项结论

**1. 选择：成立。** A 账本目录最新就是 revision 2（`35d2aaa7…6c`），44 个 `NOT_STARTED`。plan 的父日志正好是字典序最前的 22 个，无重复。城市分布：Las Vegas 7、Singapore 3、Boston 3、Pittsburgh 9。

**2. bundle：成立。** 我用真实核对器 v2 重跑真实 spec，结果除时间外与 Codex 的一致：22 个、revision 2、已排序、最长路径 232 字符。`batch_spec.json` 与 plan 一致。

**3. 真实入口：成立。** 在真实长度（批次目录 123 字符）的副本上，走真实 gate v9、runner v4、driver v13，只替换 `Popen`：

- control-upload 走到 SSH 边界，`shell=False`，payload 476,781 B，本机上限 1,980 秒；
- 未改动的真实 plan 通过真实 `validate_plan`，cutoff 为 17:55；
- batch-extract 走到第一个 worker 的 SSH 边界（账本 pin 改到副本，其他不变），recorded 等于 captured，路径 227 字符，worker argv 里路径和 SHA 成对出现。

真实账本和真实 policy 都没有变化。

**4. A 只读输入：成立。** 22 个 extraction request 都是 `role=A`、`targets=false`，control policy 的 roles 只有 A。工具是 receipt v4、supervisor v10、extractor v5。CUDA token 每个恰好一次且为空。extractor v5 里 target 读取只在 D0/V0 分支（第 62、104、144 行），A 分支不建 targets 目录。

**5. 证据边界和方法披露：成立。** 请求第 3 节没有把 `targets_absent=true` 说成目录证明，时间戳披露完整。

**6. 规划值：成立。** 我重算了：grid 12,512、max_records 13,148、物理读上限 76,592,271,360 B、活动 3,357 秒，总计 5,337 秒（约 89 分钟）。calib08 的实际速度约是这个规划的一半，所以可能更快，但门禁等待可能抵消：d0b04 的门禁跨度合计约 1,113 秒。

**7. 时钟：成立。** 记录 19:56:40 到期，晚于 18:45。

## Non-blocking

### 1. 授权到期比请求第 4 节写的更早（批准时必须处理）

请求证明了最后一个 worker 早于 18:45 返回，但没有算控制策略的到期时间。`policy_expires_at` 是 18:00。extractor 在运行中会反复检查它（`Scope.check_live`，`formal_data_extract_v5.py:66`，用服务器时钟）。服务器慢约 241 秒，所以实际在本地约 18:04 到期。

**后果：** 如果一个父日志在 cutoff 17:55 前才开始，又跑了超过约 9 分钟，会中途以 `authorization expired` 失败，整批停止，记为 `FAILED_PRESERVED`。这是 fail-closed，不会写错数据，但要另行批准重跑。

**风险很低。** 只有批次被拖慢两个多小时才会走到这里，而靠后的父日志规划都只有 100 秒左右。

**这个值是我发给用户的文字定的。** d0b04 的到期时间覆盖了最坏结束时间（13:00 晚于 12:57），这次我没有保持这个关系，责任在我，不在 Codex。

**处理：**

- a0b01 不重建：重建要换批次 id 并重走复审，不值得。批准里加一条：**batch-extract 最晚 15:30 启动**，晚于这个时间就不跑，留到下一个窗口重新准备。
- 从下一批起，`policy_expires_at` 必须不早于 cutoff 加 3,000 秒。

### 2. 这是 A 第一次走 worker v13 和 receipt v4

calib08 用的是旧版工具（receipt v3）。D0 已经用这条链跑过 20 个父日志，A 分支的本地路径也走通了，但 A 在服务器上这条链没有实跑过。如果有问题，会在第一个父日志停下，不会悄悄出错。

### 3. A 验收器已知的遗留

ledger tool 未固定，rchar 公式由 receipt v4 间接覆盖。验收时我会手工核对这两项。

### 4. 部分完成没有自动验收路径

如果在 cutoff 处停下，validator v2 会拒绝，这是 fail-closed。到时停下，由用户决定。

## 未验证

所有真实服务器行为，包括上传、门禁、提取和回执。

## 审查者、运行内容和读取范围

**身份：** Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。

**会话不是 fresh。** 这批的构成和窗口都是本会话提议的。

**实际运行（Windows Python 3.9 `-I -B`）：** 我的只读探针、真实核对器 v2，以及上面的副本走查。

**写入：** 除这份回复外，没有写项目文件。走查临时目录建在 `aris-handoff/test-evidence/` 下，已删除。核对器输出在我的 scratchpad。

**读取：** a0b01 本地控制文件和 bundle、A 账本、`batch_sources_v3`、stat 报告、时钟记录、extractor v5 源码。

**没有做：** 没有连接服务器，没有读 DB、地图、mini、数值数组或另一主线文件，没有用 GPU，没有改真实 policy，没有打印 SSH 选项或密钥路径。
