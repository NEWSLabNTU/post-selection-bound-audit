# 开发期测试历史（不覆盖最终证据）

以下均为本地测试夹具问题或测试断言修正；旧生产文件和真实 policy 未改，未连接服务器。

1. 首次 `python -I -B` 运行两份 tools 测试时，测试文件没有显式加入同目录，导致 `ModuleNotFoundError`；仅修测试 bootstrap。
2. 首次 batch SSH 边界测试全局替换 `subprocess.Popen` 时，先截获了 Python 标准库为 `platform.system()` 运行的本机 `ver`；改为替换前预热标准库 cache，使唯一被截获进程是 worker SSH。
3. 第二次 batch 边界测试在过长的临时路径触发 Windows `WinError 3`；改用 workspace 内短临时根，业务代码未改。
4. 第三次已到达 worker SSH 边界，但测试错误地在 SSH argv 而非后续 extraction argv 中查 `CUDA_VISIBLE_DEVICES=`；删除这项不属于本轮范围的错误断言。既有首批 bundle 的 CUDA 链核对不因本测试改变。
5. 首次 synthetic preparer 测试把含 `python/path/sha256` 的 plan worker 对象误与只含 `path/sha256` 的 sources pin 整体比较；改为逐字段比较。
6. 首次从受限沙箱启动本机 WSL 被 `Wsl/E_ACCESSDENIED` 拒绝；随后只对固定的本地 WSL 合成测试命令申请宿主权限，最终证据 exit 0。该失败不是测试程序结果。

最终落盘证据目录是 `LOCAL_TEST_EVIDENCE_V1_WINDOWS` 和 `LOCAL_TEST_EVIDENCE_V1_WSL`；只有其 `SUMMARY.json` 的 `overall_pass=true` 作为本轮测试结论。

