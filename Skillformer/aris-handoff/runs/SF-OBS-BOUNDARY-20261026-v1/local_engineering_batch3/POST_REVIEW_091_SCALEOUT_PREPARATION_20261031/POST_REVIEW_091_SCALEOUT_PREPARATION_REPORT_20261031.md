# 复审 091 后规模化准备完成报告

结论：用户授权的本地准备与合成测试已经完成；未连接服务器，未读真实 DB/GPKG 或 mini，未安装、未用 GPU，未运行 loader/模型，未作科学分析。所有服务器和实验执行开关保持 `false`。本批未自审，下一步仅交 Claude cross-family 复审。

## 1. 工具上传和全量 stat 请求

- shell-free 执行器 `aris-handoff/tools/scaleout_server_request_runner_v1.py`：SHA `eec570b62df6d6bb7795f113f4b6eb22fd233de57519d34c114d99f3f78f9930`。
- 三动作执行请求 `SCALEOUT_TOOLS_AND_FULL_STAT_EXECUTION_REQUEST_V1.md`：SHA `136686305e130ad7f8f1d3b8d3a806df88fb311b03a99b8b138f12e1a53ad1f8`。
- 参数/边界核对 `SCALEOUT_PARAMETER_AND_BOUNDARY_AUDIT_V1_20261031.md`：SHA `b4ff467de47b5b6212f8598080c8f42c223614f61736e23ba61905ee4d1848a7`。
- canonical 全量 stat JSON `FULL_STAT_REQUEST_V3_20261031.json`：SHA `098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647`，650,308 B。
- 构建审计 `FULL_STAT_REQUEST_BUILD_AUDIT_V1_20261031.json`：SHA `5f8094ce286c77cd046f0062c0e2f841bf63b9385e4d66dbe1cc92794a275d7f`。
- 计数：D0/V0/A = 174/133/45，共352父日志；固定 DB 路径3,295；GPKG 4；B=0。

执行请求把未来服务器工作拆成三个必须分别批准的动作：工具上传、stat request 上传、full-stat。上传只写本线新目录，要求回读 SHA、单硬链接和 mode 400；full-stat 只对固定路径做 metadata identity，不写服务器。所有服务器 Python 调用为 `-E -s -B`，没有 `-I`；四项预检为 load1≤24、MemAvailable≥8 GiB、I/O PSI some≤10/full≤5。full-stat 规划耗时2–8分钟，硬超时15分钟。

本机拒绝路径启动检查使用 CPython 3.9.25，以与请求相同的 `nice → timeout → env -i → choom → -E -s -B` 结构确认 stat v3 与 map v4 均能导入同目录 helper，并以预期 usage exit 2 拒绝；有效 summary SHA `aa23b69fa52a81ee080fffdd420f5faae6032c42d3ba28f39a77a645e2b47127`。第一次受限沙箱启动在进入 WSL 前被 `WSL_E_ACCESS_DENIED` 拒绝，没有执行工具或产生证据；有效检查仅运行一次。

## 2. 逐父日志驱动

- 实现 `aris-handoff/tools/formal_scaleout_driver_v1.py`：SHA `b323d88075e2c36ff7ebfade492567013d2c2faa542c5315b1c63ad961a6019c`。
- 测试 `aris-handoff/tools/test_formal_scaleout_driver_v1.py`：SHA `fcc8e38ef756fc98ad439f8dc9ed1e6ffa6a2d4f18fbf584a16e039d31003962`。
- 测试报告 `FORMAL_SCALEOUT_DRIVER_V1_LOCAL_TEST_REPORT_20261031.md`：SHA `f5a2d18ba11e6cd653036b13156fdc4ec3b6405f54f16855619f14facdbd6293`。

驱动按设计 v5 实现：并发1；启动闸和两次保守 PSI 样本；父日志间至少60秒冷却；逐父日志计算 max_records、fsize、output cap、read_bytes 与 rchar；8 GiB 磁盘预留；截止线后不再启动；开始前核对计划父日志属于计划角色；复用账本 v2；任一失败写 `FAILED_PRESERVED` 后立即停批；policy 初始关闭或运行中改变均不能绕过；无自动重试或清理。

唯一 WSL 合成测试使用 `/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`（CPython 3.9.25），10/10 PASS、0 skip、exit 0；完整 unittest stderr SHA `d12a094586e7d88304dc042596d2c51cbb134345c12bb7d0fb6f8ab515db2639`。测试只使用临时合成文件和合成 worker。

## 3. 静态检查和锁定状态

- runner、builder、driver 和 driver test 的 Python AST：PASS；
- 6 个服务器命令记录及1个本地测试命令记录 `bash -n`：PASS；
- full-stat JSON canonical/352/3295/4/SHA：PASS；
- 没有服务器动作、真实/mini 数据读取或 GPU 操作；
- 没有生成真实批计划、提取控制文件或执行请求；
- `execution_policy.json` 的所有动作开关仍为 false，`execution_forbidden=true`。

下一步：把本报告、三动作执行请求、参数核对、runner、driver及其测试交给 Claude 做 cross-family 复审。复审 PASS 后仍不能执行；工具上传、request 上传和 full-stat 各自还需用户单独批准。
