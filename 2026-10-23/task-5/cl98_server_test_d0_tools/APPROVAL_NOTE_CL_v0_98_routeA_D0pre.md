# APPROVAL NOTE — CL v0.98 路线 A 本地窄修订 + D0 只读预检

- 记录：用户 2026-10-31 20:24（UTC+08:00）消息原文，逐字保存（附件文本）。本附言优先于申请与提示。
- 审查方设备核对：所列 D0 绑定九项 SHA 与 T0T1_REPORT_CL_v0_98.md（d8ce5e05…）均与设备文件一致；runner 批准行常量 `批准 CL v0.98：D0 只读预检`（d0/run_d0_preflight.py 第 11 行）；FINAL_SHA_D0.txt 第 1 行 stdin e6bcd4f1…。
- 未批准：D0 第 2 步（停服、迁移、重启）、新部署目录、下一次 T1 服务器执行。

## 用户原文（逐字）

**两项一起定：批准路线 A 的本地窄修订；批准 D0 第 1 步一次只读预检。** 不安装缺失包、不做缺失模块占位；D0 停服和迁移仍未批准。

**一、AutoBot 走固定导入与构造路径。**

真实 traceback 和已取回源码提供了比 H5 先例更直接的依据：全量入口先完成了 AutoBotDataset、AutoBotEgo 的导入，随后才沿 SMART／FMAE 链因 natten 失败。两个上游入口的原文已经在本地，足够做这次修订，不必再专门读取服务器。

批准范围如下：

1. 在现有入口中实现专用 AutoBot 路由，绕过 datasets、models 的全量初始化。package 搜索路径只能指向绑定的真实 UniTraj 源码目录，不伪造 natten 或其他实际依赖。
2. 仅接受 model_name=autobot，按上游该分支构造 AutoBotDataset(config=config, is_validation=val) 和 AutoBotEgo(config=config)。其他模型名拒绝。T1、后续测试和正式训练共用同一路由。
3. 保留被绕过的两个 __init__.py 的 SHA 证据并注明“刻意不执行”，绑定实际 AutoBot 构造链。这里证明的是分派与构造参数一致，不是已经证明数值、forward 或训练等价；后者仍由既有 T2–T4 检验。
4. 同时修正 namespace package 的识别：当前 unitraj 没有 __init__.py，不能仅因 __file__ 为空就判根外。应核对其实际搜索路径恰为绑定的 unitraj 目录；空路径、多路径、根外路径或原本不存在的根初始化文件出现，都停止，不伪造 __file__。
5. 补对应反例：全量初始化文件不得执行、其他模型拒绝、真实依赖缺失仍报 ImportError、路径或 SHA 不符停止。只做这条路径，不建设通用依赖加载框架。

本地另存修订版，保留当前部署及证据，更新偏离登记、部署清单、runner／stdin 绑定和测试结果后交付。新部署目录与下一次 T1 服务器执行另批。无需先为这次窄修另写一份提示再回审。

已核的依据是 T0T1_REPORT_CL_v0_98.md：d8ce5e058428f9539197ea0f98de7507b709b74b2bb4228ecb069b1a8cda728a。没有导入报告，就没有可批准的环境例外条目；本轮不以例外表掩盖缺包。

**二、批准 CL v0.98：D0 只读预检。**

目录：D:\Codex\2026-10-23\task-5\cl98_server_test_d0_tools\d0\

绑定：
- D0_EXECUTION_REQUEST_DRAFT.md：7a9bccbae7c369b7d339bd0eacc55d56eb9e087589641c09a8784b6667ffe620
- READ_WRITE_LIST_D0.md：3907a51fb89f964eb00253400b108b4aa8897d5a8fcdcbcbbc6ec9fe15fcf968
- DELIVERY_MANIFEST_D0.sha256：fda0778f86a7a5d2c98120f640b032609065153f2155b02197f57674eb5aa204
- run_d0_preflight.py：ccebde5faf434c97f05b931284ee76cb9aaee995d2ee5c5451518043e0248ddf
- d0_common.py：e26f0dbf6023895ec9aa2d3c06646789c6117ea9ff2123e360c414d7e3fcf4a0
- remote_lib_d0.py：478e31d4ec9934045556784606f28f1fa7f2bca6f99fbcabafef97e67eb22932
- remote_d0_preflight.py：8bd5e33b2e63f3d16e22c30274e66cce80e1fc506606ad44669b109dd7508d6f
- 上级目录 runner_common_cl98.py：651a01377a6fa9b584f564a1fcefbcf8d6ce5c83481d07f80c04d11949bf8303
- 最终 stdin：e6bcd4f1388d04632548e8aa4e9c8f372c52d96157e2f2d1354a23b5afa7bfcf

只执行第 1 步，一次只读 SSH，等待上限 1,800 秒，范围和读取上限按上述清单。核完整 SHA、做本地列示，由你在执行会话确认 VPN、其他会话和闲置终端后执行；不与其他服务器操作并行。成功或失败均取回证据、报告后停，不重试、不扩读。

**加一条报告判定，不返工工具：** 当前 runner 可能在数据库快照视图未确认时仍生成候选执行绑定。若 snapshot.view 不是 confirmed，或 WAL／journal、前后变化使视图未确认，报告必须写“快照未知，候选绑定不可用于迁移批准”，不能把 runner 返回 0 当作迁移条件成立。0001 的 external 风险例外不适用于迁移生产账本。此次不另做 WAL 研究，先取回真实结果再决定。

信号掩码只证明当前忽略／阻塞／捕获状态，不能单独证明 SIGINT 必然完成清理。预检不发任何信号，也不写服务器文件。新文件先于停服写入的安排留到第 2 步申请一起审，不因本条批准自动生效。

这样仍是两条清楚的推进线：**本地修 AutoBot 真实导入路径；服务器只读核 D0 前提。** 第 9–20 批内容 SHA 缺项保留，不在本轮扩展处理。