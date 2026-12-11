
## 第 67 条（CL966，D2 开发集标签表复算日级 θ）

- 追加时刻：2026-12-05 17:29:19 +0800；读取命令在本条追加之后发起。
- 读者：「D2诊断」（Claude Code 执行会话）。
- 用途：D2（F1 规格 D-dev 部分）开发集标签表复算日级 θ。
- 表：241 `/home/thsxw/cl131/cl183_seed1/table_real`，HEADER.json SHA-256 851b774a4dac14dede299e3cfe7ac3c372fc7bb7c2175010e36ee805eb5e0149（解锁文件所记的 label_header_sha256，与 REPORT_CL231 所记前后缀相同）。
- 解锁文件：241 `/home/thsxw/cl131/policy_real_cl231/unlock/REAL_LABEL_UNLOCK_v1.json`，SHA-256 ca2992dbcd681d4cf53576b54c542bdf33e08bfea0835597b97250a9d8f29342。
- 命令：`nohup setsid bash /home/thsxw/cl131/cl966_d2/code/run_d2.sh full /home/thsxw/cl131/cl966_d2/b_real <表> <解锁文件> /home/thsxw/cl131/policy_real_cl231/runs/own/report_P7.json`（run_d2.sh SHA-256 00c87c3606cb3c78cc705a05d53b799f022e9ed2ca1787aad2478f32281d9fc8）；一个进程，至多打开该表一次；只用 CPU。
- 输出目录：241 `/home/thsxw/cl131/cl966_d2/b_real`。
- 批准依据：`T5\cl966_heldout7b_d2_dev_dependence\SUPPLEMENT_02_CL966_STEP2_SEGMENT_B.md`，SHA-256 65c1c527240b2f27d621c006a5232e52e3a60e77600f6b57f62d405859e47abd；负责人 2026-12-05 16:04 的同意见同目录 `OWNER_MESSAGE_2026-12-05_1604.txt`。
- 本条不记结果；结果见 CL966 段 B 的执行报告。
