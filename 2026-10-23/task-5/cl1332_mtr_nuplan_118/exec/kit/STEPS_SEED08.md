# 08（20261008）怎么接

前提两件：08 第 40 轮检查点在 Lab Drive 上有了副本；负责人或统筹对 08 发了放行件。没有放行件，只能做到第 3 步的核对，不出生产启动脚本。

以下命令都在 `exec\kit` 里跑，`PY` 是本机 Python 3.9 的完整路径，输出目录都要是新的。

1. 写检查点说明，四个字段照 `PLACEHOLDER_CHECKPOINT_08.json`：`seed`、`run_id`、`weights`（118 上看到的副本路径）、`weights_sha256`。摘要抄训练侧的回执，不自己编。
2. `PY -B make_seed_r3.py CHECKPOINT_08.json ..\s08_seed`，出 08 的权重说明、评估配置、九份作业、账本程序、判定脚本、读取脚本和 `config_s08.json`。
3. `PY -B make_set_r2.py ..\s08_seed\config_s08.json ..\s08_r1`，出 `start\START_CHECKS_S08.sh`。先跑替身测试：
   `PY -B test_set_r4.py ..\s08_r1 s08 ..\s08_seed\tools\ledger_4090_s08_pc.py "C:/Program Files/Git/bin/bash.exe" 新目录 4`
   这个测试含生产部分，要等第 6 步的那套出来才能整份跑过；在此之前可以用测试用的假放行件造一份来跑，假的不交付。
4. 起核对：用 `run118.py` 发 `START_CHECKS_S08.sh`，用 `remote\wait_checks_s08.sh` 或 `read_checks_s08.sh` 读。七项核对都在这一次里跑，K7 的比较也在里面。
5. `judge08.py` 判 K1、K8。K7 若有超过 0.1 mm 的窗，填 `PINS`（字段照 `PINS_K7CAUSE_s07_regression.json`；`header_sha256`、`ledger_sha256` 抄 `gpu1_originals_s08` 的读回，`above`、`severe` 抄 K7 那一行），再 `PY -B make_cause.py PINS_08.json ..\launch_k7cause08.sh`，发出去查因。
6. 五条全过、K1 和 K8 过、放行件到位：把放行件的路径、摘要和回执写进配置的 `release_doc`、`release_doc_sha256`、`release_receipt`，换一个新输出目录再跑一次 `make_set_r2.py`，得到 `START_PROD_S08.sh`。放行件里必须写着两份生产作业的摘要，否则程序拒绝。

和 07 相比要留意的两处：08 的七项核对一次跑全，`originals` 也改成两进程，因为三进程要 19,001 MiB，共卡时放不稳；08 的账本程序、权重说明和评估配置服务器上还没有，由启动脚本第一次带上去。
