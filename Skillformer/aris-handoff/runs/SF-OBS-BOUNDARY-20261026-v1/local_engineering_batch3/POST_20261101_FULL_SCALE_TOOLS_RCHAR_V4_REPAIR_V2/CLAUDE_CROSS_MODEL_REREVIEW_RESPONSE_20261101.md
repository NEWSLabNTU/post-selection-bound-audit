总判定：BLOCK

前次的 B2（四个包装层）、N1、N2 都修好了。阻塞有两处：B1 只修到测试层，真实批次仍然跑不起来；验收器 v3 还有一处公式未绑定。两处都是失败关闭，不会产生错误结果，改动也都很小。

这份判定不授权任何服务器动作或实验。

清单 `REVIEW_INPUT_MANIFEST_V2.json`（`1a52f0da…da34`）24 项 SHA 全部相符。

## Blocking：2

### B1：driver v12 的策略门比对的是 v11 的 SHA，所有真实 `batch-extract` 都会被拒绝

- `formal_scaleout_driver_v11.py:287` 要求 `entry["approved_driver_sha256"] == sha256_file(Path(__file__))`。
- driver v12 用 `_load_exact` 加载 v11，`module.__file__` 是 v11 的路径。v12 没有改它。worker v12 第 115 行有 `_v11.__file__ = __file__`，runner v2 第 84 行对 v1 也这样做，driver v12 漏了。
- runner v2 第 65 行又要求 `approved_driver_sha256 == DRIVER_V12_SHA256`。

两个条件不可能同时满足：批 v12，真实 `run_batch` 拒绝；批 v11，runner v2 拒绝。

我用真实的 `_v11.validate_policy` 和合成 policy 跑了一次：

| 情况 | 结果 |
|---|---|
| `approved=v12`（runner v2 要求的值） | `REFUSED: policy does not bind this plan/driver/ledger/role` |
| `approved=v11` | 接受 |
| 只在内存里设 `_v11.__file__ = v12`，`approved=v12` | 接受 |

拒绝发生在 `validate_plan` 内，早于输出目录、账本变更和 SSH，所以没有副作用。但请求第 2 节第 2、4 问的答案都是否定的：提取动作进不了 driver v12 的真实流程。

测试没发现，是因为 `test_matching_driver_sha_reaches_run_batch` 用的 `FakeDriver.run_batch` 是替身。`LOCAL_TEST_REPORT_V2.md` 第 1 节“SHA 相符时确实走到 `run_batch`”只对替身成立，说得过头了。

**最小修复：**

1. driver v12 加 `_v11.__file__ = __file__`。
2. 加一个测试，用 v12 的 SHA 让**真实** `run_batch` 走过 `validate_policy`。worker 仍可注入。
3. 更新 runner v2 的 `DRIVER_V12_SHA256`，并更新随之变化的 SHA。

我验证过这个修复够用：在内存里应用修复后，把现有 `test_formal_scaleout_driver_v11.py` 指向 v12 的模块状态跑，57 项中 56 项通过，真实 `run_batch` 的流程全部走通。唯一失败的是 `test_limit_formulas_remain_exact_and_output_cap_scales_per_parent`（`1895841408 != 536886912`），它断言的是旧公式，这是预期内的。

driver v12 和 runner v2 不上传，所以 `control_upload.sh`、它的 manifest、plan 和七个服务器文件都不用改。上传请求第 3 节的 runner SHA 要更新。

### B2：验收器 v3 用普通 import 加载公式

`validate_full_batch_acceptance_v3.py:21` 是 `import formal_rchar_formula_v4 as rchar_formula`，第 32–41 行用它核对 hard limit 和回执的公式 provenance。它是全量批次的生产验收入口，确实在核对 rchar，但没有固定 SHA。请求第 3 节明确要求把这种情况列为 blocking，所以我照此列出。

实际风险很低：它和 driver v12 读同一个文件，只是分属两个进程。修复同样很小：照包装层的做法校验字节后加载，并加一条负例。

**前次回复漏了这一处。** 前次的 B2 只列了四个包装层，现在是我补上。

## Non-blocking

- **N1：规划入口按名字 import。** `formal_scaleout_batch_builder_v3.py` 和 `prepare_scaleout_batch_v2.py` 用名字 import driver v12 和 worker v12，不校验 SHA。公式由这些包装层自己固定，plan 的 limits 在运行时会由已固定的 driver 重算并比较，所以不阻塞。`prepare_first_full_batch_plan_v1.py` 也 import 公式，同样只用于规划；我只确认了它引用公式，没有逐行读。
- **N2：`test_each_runtime_wrapper_rejects_changed_dependency_bytes` 只测 `_verified_bytes` 这个函数。** 我另外跑了真实启动的负例，结论见 B2 分项。可以考虑改成正式测试。
- **N3：rcharv4tools 的 policy 条目没有实际 init 和 open 过。** gate v8 对这个 upload-only 条目的流程，我没有在 policy 副本上试跑。它失败时是关闭的，建议在初始化时顺带确认。
- **N4：首批 D0 plan 要按 `batch_sources_v2` 和最新账本重建。** 这与请求第 6 节一致。

## 分项结论

| 项 | 结论 |
|---|---|
| B1 | **未关闭。** v1 原样保留（`8ef4cc3a…7226`）；v2 从已校验字节加载 v1 和 v12；错误 SHA 在 `run_batch` 前拒绝，已测；`-I -B` 可启动，不依赖工作目录。但真实 `run_batch` 进不去，见上 |
| B2（四个包装层） | **已关闭。** 四个包装层都固定校验前代和公式 SHA，从校验过的字节 `compile`，没有第二次按路径读取，所以不存在 TOCTOU。我在只含相关文件的临时目录里，用 `-E -s -B` 实际启动了 16 种情况（4 个入口 × 前代或公式 × 改动或缺失），全部 rc=1 且原因正确。固定 SHA 与清单和文件一致。验收器的公式未绑定，见上面的 B2 |
| N1 | **已关闭。** Linux 测试真实运行 worker v12、supervisor v10/v9、receipt v4/v3，extractor 明确是合成 fixture。D0 和 A 都覆盖；五项 limits、rchar、formula、max_records、canonical、v3 `load_receipt`、supervisor v6 schema 都有实际断言。报告明确更正了旧表述。三次 Windows 和 WSL 编排失败都保留了，没有冒充 PASS。另外，driver 实际使用的 `receipt_v2.load_receipt` 我也用真实 v4 回执试过，D0 和 A 都接受 |
| N2 | **已关闭。** `batch_sources_v2` 只切换 worker、supervisor、receipt 三项，v1 仍在。闭包恰好七个文件。我解码了脚本的嵌入内容，与本地文件逐字节相同。我把脚本复制一份，把工作根改到 WSL 临时目录、去掉主机压力预检后实际运行：exit 0，7 行 FINAL，stderr 为空，mode 400，nlink 1，没有 partial；第二次运行因目标已存在而拒绝。服务器的三个入口在只有七个文件的目录里，用 `-E -s -B` 启动后都只报参数错误（exit 2），没有缺模块或 SHA 错误。upload-only plan 的 `batch_extract_authorized=false`，请求仍要用户另行批准，真实 policy 里没有 `scaleout_batch_rcharv4tools` 条目 |
| 门槛回归 | **成立。** 公式是 `4*(S+M)+512 MiB+12 MiB*max_records`。v9、v11、v3 的 SHA 未变，所以它们的计量、清理和门禁代码未变。包装层只替换 rchar，物理读公式和 I/O 门槛未动。真实 policy 仍是 `f6d6d08f…0fa5`，calib04 仍锁定。上传包还只是未批准的请求 |

**对 calib08 的影响：无。** calib08 用 runner v1、driver v11 和服务器上现有的工具，不经过这两处。

## 实际运行和读取了什么

**运行（只写临时目录，或我的 scratchpad）：**

- `test_scaleout_rchar_v4_repair_v2.py`：Windows `-I -B` 8 项，其中 2 项跳过；WSL `-I -B` 8/8。
- `test_scaleout_rchar_v4_upload_prep_v1.py`：WSL 3/3。
- 我自己写的只读检查脚本：策略门探针、driver 测试套件指向 v12、`receipt_v2` 检查、上传脚本沙箱运行、16 种负例启动、嵌入内容解码比对。

**读取：** 本轮工具和测试的源码、`driver v11`、`runner v1`、`receipt v2` 和 `gate v8` 的相关部分、请求、报告、两份证据 `SUMMARY.json`、`batch_sources` v1 和 v2、`rcharv4tools` 的三个控制文件。真实 `execution_policy.json` 只读。

**没有做：** 没有连接服务器，没有读 DB、地图、真实或 mini 数据、已有数组，没有查 GPU，没有改 policy，没有发送外部 API 包。除这份回复外没有写项目文件。

## 审查者身份

模型 Claude Opus 5.5（`claude-opus-5-5`），提供方 Anthropic。代码作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个会话提出了 rchar 方向，也做过前次审查。

前次 B1 的修复建议是我写的，只说“走到 `run_batch` 之前的 SHA 检查”，范围偏窄，也有责任。

本判定不授权任何服务器动作或实验。
