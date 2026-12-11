# DECISIONS CL125（自动执行中执行者自己做的选择）

时间为本机 +08:00；241 服务器时钟与本机一致（launch 记录 12:05:22，本机 12:05:20 发起）。

- **D01 输入核对**：PROMPT SHA256 `ab21656b…` 一致。CL118 `tool\` 四个文件 SHA 与 PROMPT 所列前缀一致（expected_h5 `5c3b7347…`、launch `8287a525…`、status `d09d273f…`、runner `c4881d38…`）。CL123 `DELIVERY_MANIFEST_CL123.sha256`（`e90002b7…`）在本任务开始时已存在，`sha256sum -c` 594/594 OK，因此 B 部分无需等待；`bench_139.py` `24f257fc…`、`speed_139.py` `740fb1e7…`、S4 manifest `5728b4bc…`、formal_139 各文件均在清单内且一致。根 0002–0020 合计按 `h5_stat_139.txt` 计算 = 470,598,864,951 B，与 PROMPT 一致。
- **D02 密钥连通测试**：命令与 PROMPT 相同，只多加 `-o ConnectTimeout=15`（避免网络挂起时卡住 launch）。139 的 STATUS 与 verify.txt 用同一把钥匙、一次 SSH 读取（`cat STATUS; echo ===VERIFY; cat verify.txt`），只读。
- **D03 每项大小**：每个根目录的"该项大小" = 该根 `0.h5` + `file_list.pkl` 的字节数（`h5_stat_139.txt`）。每项开始前要求 `/mnt/evo` 可用 ≥ 该项大小 + 100,000,000,000 B。0002 已有 20.7 GB 截断文件，仍按完整大小计（保守）。
- **D04 DONE 与 h5_stat 的顺序**：照 PROMPT，40/40 OK 才写 `DONE`，之后再写 `h5_stat_241.txt`，并在 events 记 `STAT rc=… lines=…`。轮询看到 DONE 时以 STAT 事件确认 stat 已写完。
- **D05 runner 在 launch 之后改过一行**：launch 时 `run_cl125.py` 的 `bench` 项为 `None`（拒绝）；第 6 步脚本完成测试后才把 `bench_241.sh` 的 SHA（`ef102af5…`）写入，其余行未变。launch 与 status 脚本 SHA 未变（`98475f68…`、`59a79cce…`）。
- **D06 本地测试的环境问题**：Windows 上 fork 慢，测试等待 job 结束的上限由 60 s 提到 400 s；夹具补上根 0001 的文件（否则 stat 返回 1）；低空间用例的期望值算错一次（应拒绝第 4 项，即调用 3 次 rsync），已改正。测试代码改动不涉及被测脚本。
- **D07 bench 的输入 SHA 核对**：Git Bash 的 `sha256sum` 输出带 `*`（CL123 D13 同一问题），bench 脚本改用 `sha256sum -c inputs.expected` 核对上传的 4 个文件，Linux 与 Git Bash 行为一致。
- **D08 bench_241.py 只改了注释**：路径全由命令行传入，所以 241 版只改头部注释；仍会跑 CL123 原有的 seq_1proc、rand_1proc、raw_seq_2GiB（NVMe 上耗时很短），报告以 PROMPT 要求的 seq_4proc、rand_4proc 为主，其余如实列出。seed-1 manifest 用 CL123 当时用的同一文件（S1 139 的 `sample_manifest.jsonl`，`1c2aa9eb…`，前 15,744 行 = seed 1）。两个 manifest 以 gzip+base64 嵌入脚本，上传到 `bench/` 后逐个核对 SHA。
- **D09 B2 的 GPU 绑定**：按 bus `00000000:04:00.0` 找卡，以该卡 UUID 作为 `CUDA_VISIBLE_DEVICES`（避免 index 顺序歧义）；B2 开始前与每次运行前都检查一次空闲，不空闲就跳过（不等待）。
- **D10 B 部分 GPU 裁定的形式**：PROMPT 同时要求"GPU 由命令行裁定"与"运行时先 GPU1 再 GPU0 选空闲卡"。做法：`--gpu-bus` 为允许的卡列表（只能 GPU1 在前），每张卡各生成一份 payload（payload 绑定 bus 与 CUDA_VISIBLE_DEVICES），启动脚本依次检查并部署第一张空闲卡的 payload；都不空闲 STOP。
- **D11 输出目录**：部署目录与写域都放 `/home/thsxw/unitraj_formal/{code,runtime}/task_CL125_formal_s20261007`（部署目录里也有 job/entry 日志，同样需要在 evo 被清理时保住）。代码本身应另存 GitHub（Jerry 的要求，见待裁定）。
- **D12 配额与下限（输出盘 /home）**：配额 4,294,967,296 B（= seed 1 正式运行预占，CL123 7.4：100 epoch 写入【估计】约 2.8 GB）；下限 150,000,000,000 B（= CL118/CL123 在共享数据盘上的下限）。/home 当前可用 5,567,605,673,984 B（CL123 #87），远高于下限。是否要更高的下限列入待裁定。
- **D13 生成器在 Windows 上的编码**：`entry_template()` 读取子进程输出时，本机默认 GBK 导致 UTF-8 解码失败；给子进程加 `PYTHONIOENCODING=utf-8`。formal 测试的 bash 改用 `Git\usr\bin\bash.exe`（与 CL123 相同）：`Git\bin\bash.exe` 启动器会把 `/usr/bin` 放到 PATH 前面，盖过假 df。
- **D14 lineage**：`--first-seed-lineage-sha256` 照 CL123 formal_139（CL123 D04、D13）必填、工具不代填；测试只用 `abab…`。
- **D15 B2 跳过**：bench 时 GPU1 显存 14,976–15,448 MiB、8 个他人计算进程，按 PROMPT"GPU1 不空闲就跳过 B2，不等待"，脚本直接跳过，没有重试或等卡。
- **D16 第 6 次只读状态**：DONE 之后先跑第 6 步，再读一次状态（status_06）确认无残留进程并记录最终 `du`/`df`，作为第 6 节"写入的路径与大小"的依据。该次也只读。
- **D17 B 部分试生成**：用真实 `evidence\h5_stat_241.txt` 与测试 lineage `abab…` 跑了一次 `make_formal_payload_241.py`，输出只写到本会话 scratchpad（不在交付目录内，不是交付物），用来确认生成器在真实输入上可用、`start_241.sh` 语法正确。`formal_241\out\` 不存在（未生成正式 payload）。
