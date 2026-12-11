# Claude cross-family limited review request：d0b07 本地 bundle 与一次性定时方案

请以只读方式复审本地 d0b07 40-parent D0 bundle、执行请求、全锁 init 草案和一次性定时执行方案。

输入清单：D0B07_REVIEW_INPUT_MANIFEST_V1.json  
输入清单 SHA-256：78a28797b48e12b3aff74efda30977b7b364619efa9704a2912b807a2e8f1fa0。

请先逐项核对 manifest 中原件 SHA，再给出 PASS 或 BLOCK，并把 blocking 与 non-blocking 分开。请记录 reviewer 身份、模型家族及会话是否 fresh。

## 审查范围

1. 40 个父日志是否精确来自 D0 revision 184 的 NOT_STARTED，排除 2021.05.14.00.01.18_veh-30 后按字典序取前 40 个、无重复；城市是否为 Pittsburgh 15 / Singapore 25。
2. control_upload.sh 是否为 801,455 B、小于 runner v4 的 1 MiB 上限，因而没有理由缩减 40 个父日志；request spec、canonical spec、plan、120 个上传文件、manifest 与控制脚本绑定是否一致。
3. t8c1102b 时钟记录是否固定为 SHA 58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4；测量时刻、offset -242 s、round trip 1.093 s 和 driver 公式 -274>=-300 是否与原件一致。
4. 时间计算是否正确：start deadline 07:00，next mainline action 09:00，local clock basis，cutoff 06:55；最后一个实际启动的父日志在 3000 秒本机上限内严格早于 07:45 返回；policy expiry 07:50 不早于 cutoff+3000 秒，且整批上界内时钟记录未满 24 小时。
5. verifier v2 与 static checker 结果是否支持：最新 ledger、字典序、全部 NOT_STARTED、历史父日志缺席、worker request/extraction argv/公式/工具 SHA、CUDA_VISIBLE_DEVICES= 恰好一次且为空、最长证据路径 232<240、固定 batch_sources 和 expiry 余量。
6. 执行请求与 init draft 是否精确绑定 gate v10、runner v4、driver v13、ledger v2、plan、manifest 和请求 SHA；真实 policy 尚无 d0b07 条目是否得到明确披露。
7. 规划量、物理读粗估、硬上限、无额外等待时间和完整等待上界是否区分清楚；是否如实说明 cutoff 可能留下 NOT_STARTED，失败父日志保留 FAILED_PRESERVED。
8. 一次性定时方案是否 fail-closed：04:00 前不启动；control-upload 最晚 05:30，过时记未运行；control PASS 后才允许 batch；每一步启动前均重读 policy 确认对应 gate 精确打开、重算时钟记录年龄小于 24 小时、确认仍早于截止线；runner 返回或提权被拒后先 close 再读证据；不重试、不清理、不重连；任何异常保留 hold。
9. 本方案当前是否仅为文档，没有创建 timer、后台任务或真实 policy 条目；若要将其实现为自动执行器，是否应先作为二级工具另行测试与复审。

## 边界

- 这是生成物和执行前绑定的有限核对，不要求重审已经通过的 gate、runner、driver、worker 全部代码；若生成物会令真实入口拒绝，仍应 BLOCK。
- 允许只读本地原件和重跑两个本地校验器；不得连接服务器、读取 DB/地图/mini/数值数组/排除文件/另一主线文件、使用 GPU 或修改真实 execution_policy.json。
- 当前没有 scaleout_batch_d0b07 真实 policy 条目；control-upload、batch-extract、定时器、真实数据、K、A4 和训练均未授权。
- 若判 PASS，请明确结论是 local bundle / pre-execution binding / one-time schedule design PASS，不是服务器动作授权、数据验收或科学结论。
