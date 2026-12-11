# 读取一 D2+D4 执行链本地准备报告

合同：SF-OBS-BOUNDARY-20261026-v1。日期：2026-11-02。状态：LOCAL_PREP_ONLY / CLAUDE_REVIEW_PENDING。

## 已登记的复审

Claude B1/B2 PASS 回复原件 SHA 已核对为 `c618e04ea1e7ed02a818ed43c4f63216a5b42f065b9079720f29fa275ac27329`。tracker新增登记 Claude Opus 5.5 / Anthropic / Claude、cross-family、非fresh并延续原会话的身份，以及本次3项non-blocking和其引用的前轮NB1–5。builder导入bridge、旧shell PATH python、候选映射及partial输出等事项仅登记；本次只构建读取一执行链，没有修改已复审读取工具。

## 新增执行链

- `k_read1_common_v1.py`：固定读写根、生产reader SHA、evidence v1五项、T8 JSON SHA、文件白名单、clock/expiry和plan校验。
- `k_read1_gate_v1.py`：每个upload/read动作独立条目；init全锁、open一次、close优先、record-result。复用固定SHA的既有gate v8 keyed-policy writer，非目标条目字节保留。未启动close后也是终态，不可重开。read要同root/spec的upload已登记PASS。不同read1动作不能同时open。
- `k_read1_runner_v1.py`：固定Windows CPython3.9.13解释器检查，既有OpenSSH严格选项，shell=false，一次Popen，二进制流量上限；无自动重试、清理、重连。记录METHOD、SUMMARY、stdout/stderr。记录本地UTC及服务器原始UTC；服务器未返回时如实记不可得。
- `k_read1_remote_v1.py`：作为SSH stdin控制程序发送，不作为第11个文件安装。原负载阈值与1800秒等待、30秒采样、连续两次放行；只在自己的新root写文件。上传10文件（reader+8生产模块+spec），逐个SHA回读；读取前再次核对。reader超时/文件/CPU/8GiB地址空间限制；CPU-only且CUDA为空。此controller不改变reader规则。
- `prepare_read1_bundles_v1.py`：只读固定SHA本地parents/stat/batch_sources元数据，生成spec/plan/scope；没有DB lstat或远程动作。真实路径、size、mtime来自已存stat证据，不表示本轮重新验证了服务器状态。

报告上限128MiB；SSH stdout180MiB（含base64和gate样本）；SSH stderr1MiB；payload2MiB。报告先核声明大小，再解码并核SHA/大小，落盘后再核SHA。exit3单独登记MISSING_POSE_REQUIRES_USER并交用户；不会当正常PASS或失败重试。

evidence v1固定T8 JSON `7d2a41b1…e51f67`，五项完整保留。每动作的新用户批准另绑定request/plan/review SHA、当前hold/VPN/awake/下一动作窗口、24小时内clock记录和local/server expiry。时间预算沿用完整RTT、30秒漂移、300秒安全余量。外层require_escalated只用于runner一条命令，实际审批方法记录需未来执行者保存；代码不伪造当前已提权的事实。

## 请求和范围

最终使用 **BUNDLES_V3**。V1/V2开发bundle历史保留，未获审查或执行授权，不使用它们执行。

试跑：D0/V0/A各2父日志，共6父日志、13唯一分片，D2 5分片、D4 13分片，共18次访问。候选按分片数最少优先，其次总字节数与父日志名。reader试跑候选上限600秒，实际执行需另批。scope保留每父日志帧数和字节数。

全量：352父日志、3295唯一分片；D0/V0 D2共2873分片，D4共3295分片，总6168次访问。全量spec和plan的秒数为null，文档明确“等试跑实测后填写”，gate会拒绝其初始化和执行。试跑后按每片和每帧速率外推，计入缓存和T8争用，明确保守余量后再交用户批准；没有把编译上限21600秒当作完成保证。

请求原件：`READ1_SANITY_EXECUTION_REQUEST_V1.md` 和 `READ1_FULL_EXECUTION_REQUEST_DRAFT_V1.md`。未批准模板：`APPROVAL_TEMPLATE_NOT_AUTHORIZED_V1.json`，不能直接通过gate。

## 真实入口测试证据及限制

执行固定本机解释器的 `run_tests_v1.ps1`：7/7 PASS，exit0。完整捕获为 `TEST_OUTPUT_FINAL_V1.txt`。

policy副本使用真实gate的init/open/close/record-result，真实runner一直走到SSH Popen；唯一被替换的是Popen。没有替换验证器、gate、runner、load_plan、时间或文件读取函数。使用真实长度本地路径和固定extracted下同长度的合成DB路径，真实canonical LF政策/回执和无LF reader spec/report字节格式；真实reader与8个生产模块的实际SHA进入payload。假SSH返回格式忠于真实remote envelope，用于验证客户端解析和动作状态。

覆盖：上传+读取clean PASS；闭锁policy不触及Popen；提权拒绝/未启动按close+record-result终止；无upload PASS不能open read；exit3状态；SSH超时kill且不重连；报告声明大小超过128MiB时拒绝。每场景确认唯一Popen和shell=false；非目标policy条目的原始字节保持；已开始动作无法第二次open。

测试**没有声称真实SSH或远端controller已在服务器运行**。Popen替身不会执行remote Python；负载实际等待、服务器CPU限制和远端文件系统行为仍需Claude静态审查、未来单独批准后的SANITY_FIRST验证。

开发时系统Temp内policy副本的原子替换被沙箱拒绝，已将合成fixture放到项目可写目录后通过；本地remote-validator导入resource的Windows问题已改为仅在远端执行limits时导入。没有为此申请提权或放宽真实门禁。

## 保持的边界

未连接服务器、未启动真实SSH、未读取真实DB/数组/排除文件/地图/mini、未用GPU，未改真实policy，也未初始化真实条目。真实policy本轮核对SHA为 `d80e087eb43a505f4c73f81633299f492151fb8876994dfc1ab28ca45df34265`（与读取前核对相同）。tracker只登记用户给出的PASS/non-blocking；AMENDMENT、合同、预注册、K规则、另一主线文件均未改。读取二、K、A4、过滤器真实数据和训练不在此链范围。

Claude交付复审请求另存。当前没有Claude对本执行链的PASS；本轮本地验证和原reader PASS都不授权真实动作。
