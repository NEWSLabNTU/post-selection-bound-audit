# Claude 第2级交付复审请求：通用共存时钟链

请只读审查本地原件，按用户三级规则审查本次 gate v7 / runner v8 / preparer v5 及合成测试。合同 SF-OBS-BOUNDARY-20261026-v1；当前未授权任何真实时钟/服务器动作。不要连接服务器，不写真实 policy，不 init/open 真实条目，不读真实数据，不用 GPU。可复跑本目录 `run_tests_v1.ps1`；它只在新唯一 test-evidence 目录里保留记录，不清理旧证据。

上下文：另一主线目前任务 WK，等待 GPU 最长24小时；用户要求取消原 T8 专用绑定，使以后可如实申请时钟测量。WK 通知本身不是共存决定或测时批准。审查范围不包括研究结论或扩大实际动作授权。

请先核 manifest 的逐文件 SHA 和大小，再核三个新入口与历史版本。重点逐项判断：

1. 审批是否恰为 evidence v1 五字段、与 batch gate v10 一致；false 全 null；true 实际调用固定 SHA `c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75` 的 `validate_approval_fields`，无写死 T8/WK/原文/回复SHA。请查实际 pre-open / pre-SSH 回调，不能仅看新文件没有 EXPECTED_JOB_NAME。
2. evidence v1 本身只校验决定 JSON 和重复 reply SHA，不打开回复。新链因此补核决定同目录固定 `OTHER_MAINLINE_REPLY_V1.md` 真实 SHA；preparer 复制两份原字节并让五字段绑定副本。请检查该方式符合用户“核验决定 JSON 和回复文件”，没有新增审批字段或改 v1；检查资源上限与 false 分支不读共存文件。
3. 原 date-only 动作、transport、时钟解析/7字段/driver公式、超时、一次Popen、无重试/重连/清理、授权集合、状态机、20分钟/hold/VPN/awake门禁全部保持；生产根继续 CLOCK_GENERIC_V1，旧 v6/v7/v4 不变。新请求草案和模板不是授权。
4. 新公开 `--policy` / `--test-records-base` 是否仅服务 policy 副本与 test-evidence 路由，生产默认根不变。测试必须真 preparer→gate→runner，只替换 SSH Popen，不替换校验器、时间函数、policy或模块 globals。
5. 复跑9组：false/null、两个不同任意任务名的通用 true；false夹带字段、true/null、决定SHA错、任务名不符、实际回复篡改；另有超时。反例 gate/runner 两处都 exit2，Popen=0；正例只1次，超时也只1次；close先于证据读取、record-result与消耗后拒绝重开。原测量 bytes 应为真实 date 格式，路径应不短于生产长度。测试 review 文件只属于合成夹具，不可视为独立审查。

原测试：`D:\Codex\Skillformer\test-evidence\CG1_b95354f9cb_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\TEST_RESULT.json`，SHA `ad155c2e6cd9ebdeb45bc35cf896fb7678c249729fd1b696914a19a676be769d`。全部9组通过、最长路径186<240。请直接查原命令、policy副本、标准输出/错误、SUMMARY、audit；不要把本报告当独立证据。复跑记录原样保留；不要求真实 policy 全局前后SHA一致，另一主线可合法改动自己的条目。

请将回复另存本目录 `CLAUDE_DELIVERY_REVIEW_RESPONSE_V1.md`，记录审查者身份、实际模型与家族、相对Codex是否cross-family、会话是否fresh、是否复跑及证据路径、结论PASS/BLOCK；逐条列 blocking / non-blocking。不得把未知身份/fresh写成已确认。按用户规则若BLOCK，Codex仅可直接修一轮blocking再交回；non-blocking仅登记，不进入该修复轮；修后仍BLOCK才停下交用户。当前请求不是复审结果。
