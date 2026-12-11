# 诊断静态包单次上传批准文本草案 V3

状态为 DRAFT，待 Claude 复审和用户单独批准。新条目 `a4_raw_diag_bundle_20261106_v2` ATTEMPT1。上传 plan SHA-256 `29f42bc577215c9f6ba3b19133d6f1da986c2db03a2e82473fa14bdd5c5e53d1`，38 项前驱清单 SHA-256 `c8f062299adac8acf748bac9db9b1da8acedddb94c7a9da1e42a6e1cace1c04f`。

我批准 gate v11 和 runner v11 在 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_raw_diag_bundle_20261106_v2` 独占新建目录，单次写入并逐一校验批准的静态文件。动作上限 120 s，回传上限 2 MiB，训练产物限额为 null。此批准只覆盖静态包上传。无 GPU 查询、任务启动、旧任务回读、自动重试、重连或清理。

签发时另存最终 plan，只改 status。绑定最终计划、本文、Claude PASS、用户原文、网络预检和有效时钟证据。按现场事实填写截止、静默、共存、唤醒和占用确认。全锁 init 后 open，只运行一次已批准的 runner。先 close 再验收及 record-result，38 项全部精确匹配才登记 PASS。`read2-final-20261105-hold` 保持有效。
