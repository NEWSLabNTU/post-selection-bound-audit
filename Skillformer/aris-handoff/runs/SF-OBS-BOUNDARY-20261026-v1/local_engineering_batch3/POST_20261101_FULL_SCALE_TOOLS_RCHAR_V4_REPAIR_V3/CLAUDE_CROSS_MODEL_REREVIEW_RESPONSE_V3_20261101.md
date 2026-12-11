总判定：PASS

前次两个阻塞都已关闭，通用 GPU 工具和两条到 SSH 边界的测试也成立。

这个 PASS 不授权上传、服务器动作、GPU 查询、真实批次或实验。

清单 `REVIEW_INPUT_MANIFEST_V3.json`（`cfcb567c…ae37`）31 项 SHA 全部相符，请求 SHA `b62a4071…ffb` 相符。

## Blocking：0

## Non-blocking

1. **不要在 PASS 后改 GPU 请求文件，也不要另存新版。** runner 固定读 `READONLY_GPU_STATUS_EXECUTION_REQUEST_V1.md`，文件字节一变，gate 打开后 runner 就会拒绝。calib08 的 GPU 查询就是这样失败的：加入复审绑定时另存了 v2，runner 还指向 v1。这次的复审 SHA 只写进 approval JSON，请求文件的状态行也保持原样。
2. **边界测试防不住 runner 常量指错文件。** 测试从 `gpu_runner.REQUEST` 复制文件，再用这份副本的 SHA 做 init，所以常量指错时测试仍会通过。目前靠清单绑定和运行时拒绝兜底。我试过让 runner 读到与 policy 不同的请求字节，它在 SSH 前拒绝，也没有留下记录目录。以后可以加一条断言，把常量指向的文件和请求 SHA 比对。
3. **边界测试的断言偏弱。** 它只断言 `ssh.exe` 和 `shell=False`，没有断言远端命令和 stdin 内容。我自己写探针确认过，结果见下面的分项。
4. **这个 GPU 工具一生只能真正执行一次。** 证据目录固定为 `GPU_STATUS_ATTEMPT1`，第二次要出新版本。占用窗口编号是用户的声明，工具不核对它是否真的对应一个已批准的批次，这符合请求的设计。
5. **GPU runner 按名字 import `first_d0_server_request_runner_v3`，不校验 SHA。** SSH 目标和选项来自这个文件。旧版也是这样，协作环境下风险低。
6. **`review_response_sha256` 只校验格式。** gate 不知道正确值，要靠执行者如实填写。
7. **runner v2 → 真实 driver → 真实 `run_batch` 没有连起来跑过。** 两段分别验证过：测试让真实 `run_batch` 走过 `validate_policy`，我的探针用 runner 加载的 driver 调了真实的策略函数。runner 传参的代码和生产跑过的 v1 相同。完整一条要到首个真实批次才验证，那也是真实提取器 v5 第一次跑这条新工具链。

## 分项结论

**B1：已关闭。**

- driver v12 第 66 行有 `_v11.__file__ = __file__`。driver v11 只在第 287 行用 `__file__`，所以没有别的影响。
- runner v2 固定 `a3d924ad…7812`，与文件一致。
- 探针结果：runner 加载的 driver，`approved=v12` 接受，`approved=v11` 拒绝。driver v12、driver v11、公式、runner v1 任一字节改动，runner 都拒绝加载。
- `test_v12_sha_reaches_real_run_batch_past_validate_policy` 用真实的 `run_batch` 和 `validate_policy`，worker 是注入的合成实现。报告和差异摘要都写明了这一点，也不再把替身测试说成真实证明。
- 上传请求 v2 第 3 节的 SHA 与当前文件一致。

**B2：已关闭。**

- 验收器 v3 先校验 SHA，再只从同一份字节 `compile` 和 `exec`。没有按模块名再 import 公式的路径，pinned 模块也用了独立的名字。
- 我在临时目录复制了目录结构，真实启动验收器：公式未改时只报用法错误（rc=2）；公式改动时 rc=1，报 SHA 不符；公式缺失时 rc=1。后两种都发生在验收逻辑之前。
- 验收项、rchar 公式、物理读和 I/O 门槛都没有改。

**通用 GPU：成立。**

- 不绑定 calib08：条目名、schema、审批 schema 都是新的。旧的 calib08 批准字段不全，不能复用。
- 负例全部在 SSH 前拒绝：已释放、未担保、窗口编号为空、全空格或缺失、另一主线正在运行、下一次动作不足 20 分钟、复审非 PASS、`attempt_number` 不是 1、复审 SHA 格式错误。
- request、runner、script 任一 SHA 错配，gate 都不会打开，policy 也不变。条目上锁时 runner 拒绝，且不会调用 `Popen`。
- 未执行时关闭不消耗次数。真正启动过之后再次打开会被拒绝。
- 脚本和旧版只差一行注释。只查 `--query-gpu` 汇总字段，不查进程明细，不写服务器文件，不碰数据路径。
- 在 policy 副本上初始化时，只新增 `readonly_gpu_status_v2` 这一个条目。真实 policy 里还没有这个条目。
- 请求写明了单次汇总不能证明没有其他计算进程，也不授权 GPU 作业或训练。

**gate/runner 到 SSH 的边界：成立。**

- 两条链都用真实 gate 和真实 runner，只替换 `subprocess.Popen`，并用真实 gate 关闭。被替换的只有 policy 副本和路径常量，这些常量指向临时目录。
- 不会意外联网：`run_step` 调的是 `subprocess.Popen`，补丁打在这个模块上；`validate_runtime` 不启动子进程，所以哨兵不会在门禁之前提前触发。这一点我专门查过。
- 我的探针确认：上传链走到 `ssh.exe`、`shell=False`，stdin 是管道，发送内容与 `control_upload.sh` 的 SHA 相同，限时 120 秒，远端是 `nice → timeout 60 → env -i`。GPU 链的 stdin 也与脚本 SHA 相同。
- 上传链的负例全部 rc=2，也没有调用 `Popen`：脚本改动、manifest 改动、runner SHA 错误、多开一个开关、动作未打开。

**保护项和测试证据：成立。**

- `control_upload.sh`、upload manifest、upload-only plan 和七个服务器文件的 SHA 都没变。driver v12 和 runner v2 不在上传闭包里。
- 我自己重跑了六套测试。Windows（`-I -B`，固定解释器 3.9.13）29 项，4 项跳过；WSL（`sf_server_cu128`，`-I -B`）29 项，7 项跳过。全部通过，和报告一致。
- Windows 真正覆盖 driver、gate 和 runner；WSL 真正覆盖完整包装链和 worker、supervisor、receipt 的合成链。平台跳过的说明属实。
- 早期失败证据都保留了：Windows ATTEMPT1 和 WSL ATTEMPT1 是 FAIL。Windows ATTEMPT2 是 PASS，但因测试文件后来改过而不作为最终证据，报告也写明了。
- 真实 policy 仍是 `37e9e7c9…e5d6`，没有新条目，也没有打开的开关。我跑完所有测试和探针后复核过，`tools/` 下也没有留下临时目录。
- 门槛没有回退：rchar 公式和物理读公式未改，I/O、load、内存门槛未改，v9、v11、v3 的 SHA 未变。

## 实际运行和读取了什么

**运行：**

- 上面的六套测试（Windows 和 WSL）。
- 我自己写的四个脚本：清单核对、B1 与 GPU 探针、验收器和 runner 依赖的负例、上传链边界探针。探针只用合成 approval 和 policy 副本，临时目录建在 `tools/` 下或系统临时目录，结束后已删除。
- 探针的输出没有打印 SSH 选项和密钥路径。

**读取：** 本轮工具和测试的源码、差异摘要、测试报告、证据 `SUMMARY.json`、上传请求 v1 和 v2、旧 GPU runner 和脚本、`first_d0_server_request_runner_v3.py` 和 `scaleout_light_runner_v4.py` 的相关部分。真实 `execution_policy.json` 只读。

**没有做：** 没有连接服务器，没有读 DB、地图、真实或 mini 数据、已有数组，没有查 GPU，没有改真实 policy，没有发送外部 API 包。除这份回复外没有写项目文件。

## 审查者身份

模型 Claude Opus 5.5（`claude-opus-5-5`），提供方 Anthropic。代码作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个会话提出了 rchar 方向、做过前几轮复审，也提出了这轮的修复范围。复审 158 的漏审和前次验收器的漏审都是这个会话的。因此这轮我以实际运行真实入口为准，没有只读代码。

这个结论不授权上传、服务器动作、GPU 查询、真实批次或实验。
