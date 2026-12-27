# 08（20261008）怎么接，第二版

代替 `exec\kit\STEPS_SEED08.md`。和第一版的差别：核对里加了两卡对照；证书账可以用两张卡；两份生产账跑完后，全量比较和查因自动接着跑。

前提两件：08 第 40 轮检查点在 Lab Drive 上有了副本；08 有写着两份生产作业摘要的放行件。没有放行件，只做得到第 4 步。

以下命令都在 `exec\kit08` 里跑，`PY` 是本机 Python 3.9 的完整路径，输出目录都要是新的。

1. 写检查点说明 `CHECKPOINT_08.json`，字段照 `..\kit\PLACEHOLDER_CHECKPOINT_08.json`：`seed`、`run_id`、`weights`（118 上看到的副本路径）、`weights_sha256`。摘要抄训练侧的回执。
2. `PY -B make_seed_r4.py CHECKPOINT_08.json ..\s08_seed`
3. `PY -B make_set_r3.py ..\s08_seed\config_s08.json ..\s08_r1`，出 `start\START_CHECKS_S08.sh`。然后跑 `PY -B check_gpu0_jobs.py ..\s08_seed`。
   **先给 08 让位（统筹 12-24 批复）。** 06 的查因还没跑完，就先发 `..\supp01\serial\PAUSE_S06_FOR_08.sh`。它写下暂停标记：正在跑的那一部分跑完、结果保留，下一部分不再开始，最多等一部分的时间。回显 `NOTHING_TO_PAUSE` 说明 06 早已跑完。日志出现 `CAUSE_END s06 PAUSED`，GPU0 和内存就空出来了。
   08 的两份生产账和查因都跑完后，发 `..\supp01\serial\RESUME_S06_AFTER_08.sh`，06 从没跑的那一部分接着跑。两份脚本各发一次。
4. 用 `run118.py` 发 `START_CHECKS_S08.sh`，发一次。GPU1 上七份核对账和三项查因，GPU0 上两份对照账，两条链同时跑，互不等卡。读状态用 `..\s08_seed\remote\read_checks_s08.sh`。
5. `judge08.py` 判 K1、K8 和 K5、K6。K7 若有超过 0.1 mm 的窗，照第一版第 5 步用 `..\kit\make_cause.py` 查因。两卡对照由 118 自己判：两种装批的 18,832 个动作在两张卡上逐位相同，就写下通过文件 `K4_PASS.txt`。
6. 上面都过、放行件到位：把放行件的路径、摘要和回执写进配置的 `release_doc`、`release_doc_sha256`、`release_receipt`，换一个新输出目录再跑一次第 3 步的 `make_set_r3.py`，得到 `START_PROD_S08.sh`。发出前跑两个测试：
   `PY -B test_set_r5.py ..\s08_r2 s08 ..\s08_seed\tools\ledger_4090_s08_pc.py "C:/Program Files/Git/bin/bash.exe" 新目录 6`
   `PY -B test_start_s08.py ..\s08_r2 ..\s08_seed 新目录 "C:/Program Files/Git/bin/bash.exe"`
7. 发 `START_PROD_S08.sh`，发一次。之后全在 118 上自己跑：
   - 正式账用 GPU1。证书账用 GPU1；有 `K4_PASS.txt`，而且那一刻 GPU0 空余不少于 8,192 MiB，就再在 GPU0 上加 8 个进程。
   - 证书账有进程出错，就退回一张卡续跑，已写好的窗保留。
   - 两份账读回都通过，跑全量比较；再按比较得到的 1 mm 以上个数跑查因，最后判五条。
   - 查因每一部分开始前，主机可用内存不到 80 GiB 就等；被终止（退出码 137）就停，不自动重跑。程序每个动作只留自己那一行折线选择，不再留整批。
   - 任何一步不过就停在那一步，写在 `log/prod_s08_gpu1/after.log`。
   读状态用 `..\s08_seed\remote\read_prod_s08.sh`。

证书账用两张卡时，仍是一份作业、一份账、一个作业摘要，读回和评分照旧。每个进程在哪张卡上，记在 `RESULT.json` 的 `worker_cards` 里。
