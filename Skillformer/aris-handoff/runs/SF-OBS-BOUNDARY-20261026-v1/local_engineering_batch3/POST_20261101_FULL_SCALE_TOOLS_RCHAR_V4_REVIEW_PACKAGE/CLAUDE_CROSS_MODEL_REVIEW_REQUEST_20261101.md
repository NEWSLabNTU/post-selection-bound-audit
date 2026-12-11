# 请 Claude 对全量工具 rchar v4 接线包做一轮跨模型复审

请只读审查；不要修改文件，不要连接服务器，不要读取真实/mini 数据、DB、地图或数值
数组，不要运行 GPU 查询，不要修改真实 `execution_policy.json`，也不要发送外部 API 包。
可以运行本地合成测试或只读已保存工程元数据，但请逐项说明实际运行/读取了什么。

请给出唯一总判定 `PASS` 或 `BLOCK`，列出 blocking 和 non-blocking，并记录你的实际
模型、提供方、会话是否 fresh、是否运行检查函数、是否读取已存工程记录。用户只授权
这一轮复审；若仍有 blocking，执行者会停止并询问用户，不自动修复或开启下一轮。

## 1. 已决定事项与审查边界

用户已经决定生产候选公式为：

```text
rchar_limit = 4 * (shard_bytes + map_bytes)
              + 512 MiB
              + 12 MiB * pre_run_fixed_max_records
```

请审查实现是否忠实、闭合、fail-closed，但不要重新评判 `12 MiB` 系数本身。物理读公式
和 I/O 门槛必须保持不变。calib04 继续锁定；本轮 PASS 也不自动授权上传、服务器连接、
真实数据、全量批次、A 批次、GPU 查询、K、A4、训练或科学结论。

固定输入清单：

- `REVIEW_INPUT_MANIFEST_V1.json`
- SHA-256：`0f3ab151c1d31ea51965bc817c82aa41b80b29f1934cb9402747d0b64de61f36`

请先核对该清单中的每个文件 SHA；任一不符即 `BLOCK`，不要改文件。

## 2. 生产候选工具重点

请完整审查清单中的新版，不只审 wrapper 表面：

1. `max_records` 是否在运行前从冻结规则固定，driver、worker、supervisor、receipt、验收器
   是否对同一数值和同一公式逐层核对，缺失、矛盾或旧公式是否失败关闭。
2. physical-read 公式、I/O PSI/load/memory/output/address-space/time、单并发、无静默重试或
   清理等既有门槛是否没有被放宽；新版是否保留 v9/v11 已有的最终计量和进程组清理语义。
3. receipt v4 / supervisor v6 schema 与 driver 既有五项资源 limit 的兼容是否真实，而不是
   仅靠测试夹具迎合；SHA/provenance 是否足以拒绝旧或错配工具。
4. `python -I -B` 启动修复是否适用于 validator v3、plan v3、builder、preparer 和其他新
   CLI，而不是依赖工作目录或 `PYTHONPATH`；服务器调用仍须使用 `-E -s -B`，不要把本地
   `-I` 修复误写成服务器调用方式变化。
5. `test_scaleout_rchar_v4_package.py` 是否真正走到新版公式、完整包装链、spawn、worker→
   receipt、validator 正负例；是否存在测试只验证 import 或替身却被报告成生产链 PASS。
6. 旧版本是否确实保留；新版尚未上传，不能从本地测试推出服务器可用。

## 3. 第一批全量 D0 计划重点

请核对 `FIRST_FULL_D0_BATCH_*` 和生成器：

1. 计划是否严格为 8 个 D0、四城各 2 个；计划中的父日志是否来自当前冻结表和当前 D0
   ledger 的 `NOT_STARTED` 集合。
2. 历史首个 D0 `2021.05.14.00.01.18_veh-30` 是否明确 deferred，不能在正式导入前被
   调度；calib04 `2021.09.13.13.20.43_veh-45` 是否继续 locked/deferred。
3. 父日志数、物理读规划 `5,808,724,062 B`、中央墙钟 `1,142 s`、每父日志 gate+parent
   最坏合计 `23,040 s` 的计算和披露是否与文件一致；估算是否明确不是硬保证。
4. plan 是否只是 `PREPARED_LOCAL_ONLY_NOT_EXECUTABLE`，是否绑定 ledger head，后续运行前
   是否仍需新鲜时钟、已复审上传、运行时 bundle 和用户逐批批准。

## 4. calib08 GPU 汇总请求（辅助审查项）

请同时审查清单中的 calib08 GPU-status runner/gate/script/request：

1. 只能返回 GPU 索引、型号、显存汇总、利用率、温度和功耗，不得查询或输出任何其他
   用户/进程的 PID、命令行、用户名或进程明细；不得写服务器。
2. 必须沿用 load、MemAvailable、I/O PSI 四项预检，不满足即不执行 `nvidia-smi`。
3. 必须独立受 policy 控制、只在 calib08 尚未释放的占用窗口内、由用户单独批准；A 的
   combined upload+extract 批准不得隐含批准 GPU 查询。
4. 本地测试只能对 policy 副本运行；真实 policy 尚未初始化或打开该动作。

calib08 的 A 批次报告/combined request 在清单中仅作上下文，不是本轮全量工具实现的
生产解锁对象。A 的 synthetic coverage 已由 trace 154 限定范围 PASS，但 driver 的 A
循环、worker 调真实 extractor 的 A 路径和首次 A 账本转换仍会在第一次真实 A 批次首次
验证，不能由本轮测试补写成已有覆盖。

## 5. 已存测试证据

- Windows Python 3.9.13，`-I -B`：9 项通过、2 项 Linux-only 跳过；
- WSL `sf_server_cu128` Python 3.9.25，`-I -B`：9/9 通过；
- WSL 完整链：`supervisor v10 → nice → timeout → env -i → choom → prlimit → time → spawn`；
- 未修改的 supervisor v9 回归：25/25 通过；
- GPU-status 本地门禁：Windows `-I -B` 3/3，shell `bash -n` 通过；
- 首批 plan 生成和 plan v3 验证退出 0。

详细命令、环境、夹具失败历史和边界见 `LOCAL_TEST_REPORT_V1.md`。不要把作者报告替代为
你的审查结论；若你没有运行某项测试，请明确写“只读检查”。

## 6. 输出要求

请按以下结构输出：

1. `总判定：PASS` 或 `总判定：BLOCK`；
2. blocking（没有则写 0）；
3. non-blocking；
4. 对公式链、门槛不回退、`-I -B`、完整包装链、首批计划、GPU 汇总请求分别给结论；
5. 实际模型/提供方、会话 fresh 状态、实际运行的检查函数/测试和读取的已存工程记录；
6. 明确说明 PASS 不授权任何服务器动作或实验。

### 范围约束

这是研究工作流工具，假设协作的本机操作者；不要为恶意本机用户设计新安全体系，也不要
提出与现有缺陷无证据关联的迁移层、兼容层或新哈希框架。远程命令、凭据边界、进程清理、
数据角色和正式门禁仍属于严格审查范围。发现真实问题应如实报告，不要为凑结论制造问题。
