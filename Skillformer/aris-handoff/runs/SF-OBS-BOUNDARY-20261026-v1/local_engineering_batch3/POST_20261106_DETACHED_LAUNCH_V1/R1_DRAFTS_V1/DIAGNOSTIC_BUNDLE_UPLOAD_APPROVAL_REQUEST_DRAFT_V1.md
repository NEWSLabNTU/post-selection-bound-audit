# 诊断静态包单次上传批准文本草案

状态为 DRAFT，待 Claude 核对和用户单独批准。条目为 `a4_raw_diag_bundle_20261106_v1` ATTEMPT1。计划为 `DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V1.json`，SHA-256 `7945d1405c5be49f4761f663dffe05300fca172af8a53309358c491adc895720`。38 项来源和预期 SHA 固定在 `DIAGNOSTIC_BUNDLE_PREREQUISITE_V1.json`，SHA-256 `ffc8350ae305d1d38dc3889854f3e74fdc5df71548406541ba0b9ff33103b41f`。

## 待用户签发的原文

我批准用 gate v9 和 runner v9 执行上述静态包上传一次。只在 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_raw_diag_bundle_20261106_v1` 独占新建目录，写入 38 项已固定的静态文件并逐项回读校验 SHA。动作限额 120 s，回传上限 2 MiB，训练产物限额为 null。保留既有网络、时钟、门禁和单次 SSH 规则，不重试、不清理、不自动重连。本批准不涵盖诊断任务启动、回读、GPU 查询或训练。

## 签发和收尾

- 签发时填有效截止、静默时长、真实的共存字段、本机唤醒和占用窗口确认。绑定最新无参数 rasdial 的 NEWSLAB442 证据、既定 ICMP 预检及有效时钟。保留 `read2-final-20261105-hold`。
- 另存最终 plan，只将 status 改为 READY_FOR_SEPARATE_USER_APPROVAL。批准 JSON 绑定最终 plan SHA、本文 SHA、Claude PASS、用户原文、VPN 和时钟证据。全锁 init 后 open，只对 runner 命令按既有方法申请提权。runner 返回后先 close，再验收和 record-result。
- 仅在传输成功且远端回执的全部 38 项与计划逐一匹配后登记 PASS。否则保留现场并交用户。上传 PASS 只满足诊断任务的静态包前驱，旧 raw 占用仍由独立回读处理。
