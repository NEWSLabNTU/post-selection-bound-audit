# DECISIONS CL128（自动执行中执行者自己做的选择）

时间为本机 +08:00；241 时钟与本机一致（launch 记录 14:47:22，本机 14:47:21 发起）。

- **D01 输入核对**：PROMPT SHA256 `59c0e81e…` 一致。CL125 清单 `97fc14b1…` 一致，`sha256sum -c` 67/67 OK（含 `formal_241\` 全部 10 个文件、`evidence\verify_241.txt`、`evidence\h5_stat_241.txt`）；1144 裁定 `b520a596…`、1401 裁定 `c4ffd585…`、CL123 清单 `e90002b7…bc8d` 一致；CL123 `sandbox_tool\sandbox_ssh.py` `08732c4b…` 与 CL123 清单一致。
- **D02 改动范围**：只改 PROMPT 第 1 步列出的选卡、等卡、记录三处；另有四处必要或报告所需的改动，均写入 `formal_241_corun\CHANGES.md`：(a) `H5_STAT` 改指 CL125 原文件并按清单 SHA 绑定（原路径相对所在目录，复制后失效）；(b) 两个 runner 的 evidence 目录上移到本任务 `evidence\`；(c) 启动脚本 10 秒后的状态段由 `tail -3` 改为 `tail -c 6000` 并附 job.err（报告要求原文摘录 job 状态）；(d) `status_241.sh` 加只读摘要段（D07）。
- **D03 MPS 判定在启动脚本中的写法**：沿用 job 的定义——`nvidia-smi` 进程表中该卡 Type 含 `M` 的行，或计算进程名含模板的 `mps_name`（`nvidia-cuda-mps-server`，生成器核对模板值）。
- **D04 两张卡都查**：为记录"启动时两张卡的 memory.used/total、他人进程数"，循环不在第一张合格卡处停止；副作用是 GPU0 的 bus 不符在 GPU1 合格时也会 STOP（比 CL125 严格，属"bus 与裁定一致"的同一条件）。测试 `test_gpu_busy_stops` 新增此情形。
- **D05 启动时卡状态的记录位置**：payload 与 job.json 在本地生成并按 SHA 绑定，不能写入启动时才知道的数值。做法：payload 记录静态部分（`corun.min_free_mib=16384`、卡顺序、落空时绑定的卡、裁定文件 SHA）；启动脚本把选中的卡、原因、两张卡 used/total/free、计算进程数、MPS 计数写入 `job/start_gpu.txt`（0444）并打印到 stdout；job 在 `job_start` 行原样带出（只显示，不参与判定）；job 每次 `gpu_gate` 行也带 `min_free_mib` 与 `others_on_card`。
- **D06 两张都不合格时绑定"允许列表第一张"**：本次 `--gpu-bus` 为 GPU1,GPU0，即 GPU1，与裁定一致。
- **D07 状态读取的摘要段**：原 `status_241.sh` 只给出步记录最后一行，无法回答第 5 步(a) 的"前 500 步 loss 是否全部有限、每步时间四分位数、显存峰值、卡上他人"。加一段只读 python（241 上 evo 环境解释器，`-I -S`，只用标准库）：读步记录前 500 行（按 `loss_dtype` 解码 `loss_hex`）、timing 前 500 行（`before_batch_s` = 等数据、`batch_s` = 计算、两者之和 = 每步）、job.out 的 `gpu_sample`/`gpu_other`/`gpu_gate`。不写文件、不发信号。runner 写死的 SHA 同步更新为 `79725713…`。
- **D08 本地测试**：run1 28/31（三处测试自身问题：我写的"not a STOP"字样触发了"无 STOP"断言 → 改为小写 "not a stop"；假 owner 的 pid 类型；runner 的 evidence 位置）；run2 30/31（测试把假脚本放在 HERE 之外，`relative_to` 失败 → 按真实布局放到 HERE 下）；run3 **31/31 OK**。被测工具代码在 run1 之后只改了那一处提示文字。
- **D09 包装器的位置**：CL123 包装器把日志写到它自己的上一级目录（CL123 目录内），与"其他目录只读"冲突。把它原样复制到本目录 `sandbox_tool\`（SHA 仍为 `08732c4b…`）后运行，日志落在本目录 `sandbox_log\`，并复制到 `evidence\lineage_243\`。
- **D10 lineage 读取**：`<` 未被包装器拒绝（其只读拒绝模式含 `>`，不含 `<`），所以用 `wc -l < 路径`。只执行一次（#1，rc=0）。读取时间取本机命令前后 `date`（14:46:34 / 14:46:36）与包装器 meta。
- **D11 lineage 的状态**：快照 SHA `2f8657ae…37c7`、18,261 B、mtime 12:29:44、28 行，与 CL107 status_read_04（14:06 读）的值完全相同，说明 12:29 之后 seed 1 尚未写新的 lineage 行；243 上 GPU0 显存 28,304 MiB（seed 1 在跑的迹象）。按 PROMPT 取此快照，不做其他判断。
- **D12 EXPECTED_START_SHA**：按 PROMPT 第 4 步"用 run_formal_241.py 启动一次"，在生成并核对 payload 后把 `start_241.sh` 的 SHA `8fb3b4c4…d45d3` 写入 runner（CL125 设计为"批准后由人写入"，此处的批准即 PROMPT_CL128 本身）。
- **D13 输出目录名**：沿用 CL125 工具决定的 `task_CL125_formal_s20261007`（PROMPT 禁止改动列出项之外的行为）。
- **D14 跟踪间隔**：每次状态读取之间本机等待约 30 分钟（后台 `sleep 1790`）。
