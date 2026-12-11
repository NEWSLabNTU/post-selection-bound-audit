# 全量读取一 v4：执行前方法记录

用户本轮原文保存在 USER_APPROVAL_VERBATIM_V1.md。明确解除 d0b09 互斥并批准 upload→登记 PASS→read，各一次；read 必须本机 2026-11-03 15:20+08:00 前启动。

仅分别为每个动作的无参数 `rasdial` 和固定 Python3.9.13 `-I -B k_read1_runner_v4.py --policy <真实execution_policy.json> --plan <指定v4计划> --plan-sha256 <指定SHA>` 申请 require_escalated；不设置可复用 prefix。gate 的 init/open/close/record-result 使用默认权限；每次由真实 policy 当前 SHA 进行 compare-and-swap。runner 和负载等待均不重试、不重连、不清理。

每次 VPN 检查保存本机时间、原始输出和 exit code，只有 exit0 且含 NEWSLAB442 才 open。runner 返回后先 close，随后检查本地 METHOD/SUMMARY/stdout/stderr；上传逐10文件 SHA，读取核回传大小/SHA、D2 certificate v2 映射及 D4缺行。record-result后确认授权开关全false。服务器起止使用远端 envelope 原始 UTC，并另列本机+08:00；无法取得则明确不可得。

审批与窗口：upload 14:40 本机/14:35:58服务器到期；read 17:30/17:25:58；时钟 t8c1102b SHA58c013be…cbf4、offset -242s；用户确认120分钟，18:50前无另一主线新 preflight/launch，hold k-read1-full-hold-20261103 尚未释放。有效时钟和预算由原门禁核对。

仅指定root，10文件上传，spec 3295 DB分片只读；CUDA_VISIBLE_DEVICES为空，不读B/数组/地图/排除文件，不触及另一主线路径。报告上限128MiB、stdout180MiB、stderr1MiB、payload2MiB。失败/超时/未知保留hold；缺pose或D2不符照实登记后释放；成功必须先登记、确认全锁，再释放。upload成功后hold继续覆盖read。读取二、K、A4、训练未授权。
