VERDICT: PASS

B1 到 B4 都已关闭，blocking 为 0。这个 PASS 只覆盖修复后的工具代码。它不授权服务器动作、真实数据读取、真实 K、A4 或训练，真实 K 的每一步仍是三级事项，需要用户逐项批准。

增量 manifest 的 23 个文件 SHA 全部相符。旧的 v1、v3、v5 文件没有改动。真实 policy 是 `e6c2f256…a1f3`，没有改动。

## 逐项结论

**B1：已关闭。** 我用真实的 4 个 timeline 文件和 45 个冻结 A 调用 bridge v4 的 `prepare_binding`，通过：每个文件选中 12、10、10、13 个，跳过 444 条非 A，只在内存里验证，没有输出内容。同样的文件去掉末尾 LF 或多加一个 LF，都被拒绝。多声明一个不存在的 A 父日志，也被拒绝。

**B2：已关闭。** 用真实 extractor 的写法 `formal_data_boundary_v3.canonical` 生成排除文件，v2 能正常计数。没有 LF、两个 LF、CRLF 都被拒绝，A 的 spec 也被拒绝。我没有打开任何真实排除文件。

**B3：已关闭。** compare v2 在两边都是 0 行、某个父日志没有行、某个父日志只有一边有行时都 exit 2；两边都齐时报 `MATCH`，并逐个父日志输出行数。boundary v6 的 `_pre_k_checks` 拒绝以下情况：有 0 行的父日志、缺一个冻结父日志的行数、行数合计对不上。

**B4：已关闭。** scope 只有 1 个 D0，或者只有 D0 没有 A，都会被拒绝：`missing-ego-pose scope omits a K D0/A input parent`。D0 加 A 全部覆盖时通过。

**k_gate 动态测试：** 我带上它要的参数重跑，真实 `read_k_controls` 和 `k_gate` 用的是临时目录里的合成 policy 和 controls：1 个正例通过，7 个负例全部拒绝，没有读真实 policy。

## Non-blocking（只记清单）

1. **测试证据里记的 policy SHA 和真实 policy 不一致。** Attempt 2 记的是 `af7c5c7c…f175`，而真实 policy 一直是 `e6c2f256…a1f3`（17:59 登记 a0b02、d0b05 之后就没变过）。捕获脚本在 WSL 里取 repo 路径，可能读到了别的副本。不影响工具结论，但报告里要说清这个 SHA 是哪个文件的。
2. **测试入口要带参数或环境变量才能跑。** 不带时直接失败。执行记录里写明用法即可。
3. **上一轮的 non-blocking 照旧留在清单上。** 特别是 inventory 生成工具还没有，以及真实 K 申请前要端到端跑一次 `selection_worker`。

## 离真实 K 还差什么

1. inventory 生成工具。比较器需要两份 inventory，从获批来源生成，并用固定 timeline 证明行完整。
2. 真实缺行计数，范围由用户定。我建议 D0、V0、A 全部 352 个一次查完。
3. D0、V0 全部提取完。目前 D0 52/174，V0 3/133。
4. 用合成 store 端到端跑通 `production_run`。
5. 真实 K 申请和用户的冻结决定。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。会话不是 fresh。

**实际运行（Windows Python 3.9 `-I -B`）：** 修复后工具的真实入口，用在我造的输入上；真实 `prepare_binding`，用在真实 timeline 上；`_pre_k_checks` 直接调用；Codex 的 `test_formal_k_gate_v6.py`。临时文件都在我的 scratchpad。

**写入：** 除这份回复外，没有写项目文件。

**读取：** 本包文件、4 个固定 timeline 工程 JSON（A 的内容只在内存里验证）、三个角色账本（只用父日志和角色）。

**没有做：** 没有连接服务器，没有读 DB、地图、mini、数值数组或真实排除文件，没有用 GPU，没有改 policy。
