# 诊断静态包单次上传批准文本草案 V2

状态为 DRAFT，待 Claude 复审和用户另行批准。条目 `a4_raw_diag_bundle_20261106_v1` ATTEMPT1。上传 plan SHA-256 `540c52994b73820538e3f92115e9fdd269033fa4191b08f7d700c989f2f99830`。前驱清单为 `DIAGNOSTIC_BUNDLE_PREREQUISITE_V2.json`，SHA-256 `ec62d5f6a0fed12a9e2b5e8ea4847ae971553472e479c23d91c95f2d6e4c4a2e`。

我批准 gate v10 和 runner v10 在 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_raw_diag_bundle_20261106_v1` 独占新建目录，一次写入并逐个回读校验固定的 38 项静态文件。动作上限 120 s，回传上限 2 MiB，训练产物限额为 null。无回读旧 task、GPU 查询、训练、重试、清理或自动重连。

签发时另存最终 plan，只修改 status。批准 JSON 绑定最终 plan、本文、Claude PASS、用户原文、网络和时钟证据。按现场事实填写截止、静默、共存、唤醒和互斥确认。全锁 init 后 open，只对一次 runner 命令申请提权。返回后先 close 再验收和 record-result，全部 38 项精确匹配才登记 PASS。旧 raw 占用和 `read2-final-20261105-hold` 的处理保持独立。
