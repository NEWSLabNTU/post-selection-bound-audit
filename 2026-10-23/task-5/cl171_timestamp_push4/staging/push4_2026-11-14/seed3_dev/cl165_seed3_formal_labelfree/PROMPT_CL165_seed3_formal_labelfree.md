# CL165：种子 3 最终 checkpoint 的正式运行（只做不含标签的部分）

执行方：做过 CL135 与 CL143 的 Claude Code 会话（或读过它们报告的新会话）。审查方派发，2026-11-14。

`T5` = `D:\Codex\2026-10-23\task-5\`。本机只写 `T5\cl165_seed3_formal_labelfree\`。241 上只写 `/home/thsxw/cl131/formal_s20261008/`（新建）。

做法与种子 2 的 CL135、CL143 相同，工具、缓存、名单都沿用，不重建。先读 `T5\cl135_seed2_formal_labelfree\REPORT_CL135.md`（0f5ac15a…，以该目录 SHA 清单为准）与 `T5\cl143_t3_supplement\REPORT_CL143.md`（6a2ae48c…），照其中最终采用的命令与参数做；下面只写与种子 2 不同的地方和必须满足的条件。

## 0. 边界（硬要求）

- **不跑任何 dev 打分**：`scoring.py`、`predictor_quality.py` 不出现在本任务里；不读 dev 的未来真值字段；不调用 `check_split` 的解盲。打分是下一次派发，要先过最低可用性门。
- 不读、不列 confirmation 与 sealed。不碰种子 1（243）。不读种子 2 的任何打分或分析结果。
- 种子 3 的训练写域只读：只允许 `ls`、`stat`、`tail`、`sha256sum` 和只读复制一个 checkpoint 文件。
- 评估配置：`float32_matmul_precision = highest`，确定性算法开启，`CUBLAS_WORKSPACE_CONFIG=:4096:8`。
- 选卡（用户 2026-11-14 00:35 同意共卡）：每次连服务器先 `nvidia-smi`。优先用没有任何进程的卡；否则用空闲显存较多且不少于 8 GiB 的那张；都不满足就停下报告。不为挤进去改批大小或任何参数；显存不足报错即停，不重试。报告写明每一步用的卡、当时卡上其他进程的个数与显存。不 kill、不干扰任何其他进程，尤其不动 `nvidia-cuda-mps-server`。
- 其余常设约束不变：不用 `sudo`；不安装任何东西；SSH 用密钥加 `-o BatchMode=yes`；不向已存在的终端发送输入；只删除本任务自己创建的文件；不把大型数据集复制到 `/home`。

## 1. 确认种子 3 已正常结束，取最终 checkpoint

1. 只读确认：训练进程已退出；有运行结束记录（`terminal.json` 原文列出）；`RUN_LINEAGE.jsonl` 有 1 行 run_start 加 100 行 checkpoint_complete，prev 链连续；`checkpoints/` 下 epoch 001–100 齐全、无 `.part`；stderr 尾部没有 error 或 Traceback。**训练还没结束就停下报告，不等待、不轮询。**
2. 冻结的 checkpoint 是最后一个 epoch（epoch 100），与种子 2 相同。
3. 只读复制到 `/home/thsxw/cl131/formal_s20261008/ckpt/`，算 SHA，必须等于 lineage 最后一行的 `checkpoint_sha256`。不符就删掉自己的副本并停下报告。
4. 记录总训练时长、最后一个 epoch 的 loss 均值与学习率（只读日志，只报读到的值）。

## 2. 沿用的输入（先核对 SHA，不重建）

- 输入缓存 `/home/thsxw/cl131/formal_s20261007/cache_v2/`：`HEADER.json` 为 `b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002`，`WINDOWS.jsonl` 为 `0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57`。缓存只含输入，与种子无关，直接用，只读。
- 7b-T 窗口名单 `T5\cl135_seed2_formal_labelfree\THROUGHPUT_7bT_WINDOWS.csv`（01b3d9c8…，100 个窗口）。
- 工具包与 CL135 相同（tools bundle 914a27ae…）；T3 脚本 `T5\cl143_t3_supplement\cl143_t3.py`（ed438257…）。
- 不做 7b-T 测速（种子 2 已测，测速与种子无关），不做原位换入对压紧的对照（CL137，登记不要求按种子重复）。

## 3. 不变量测试（最终 checkpoint）

在名单的 100 个窗口上运行 T1–T5、置换不变性、批次组成翻转。判读与 CL135 相同：
- T5：轨迹最大差 ≤ 1e-5 m，模态分数差 ≤ 1e-6，Top-1 槽位相同；
- 置换与批次翻转：轨迹最大差 ≤ 1e-3 m 且 Top-1 槽位相同。
报告每项的最大差、出现最大差的窗口、Top-1 是否有变化。任一项超出容差：**停下报告，不进入之后的步骤。**

## 4. 403 条并列顺序记录的对照

与 CL135 第 6 步相同（清单 `T5\cl133_dev_to_241_and_783\MAP_TIE_ORDER_403_RECORDS.csv`，af0c2735…85dc；沿用 CL135 的脚本）。用种子 3 的最终 checkpoint。超出容差不阻塞后续，但单列。

## 5. 全量动作账本（不含标签）

- `cl131.ledger --cache <cache_v2> --out /home/thsxw/cl131/formal_s20261008/ledger --matmul-precision highest --batch-size 128 --store full`，全部 2,915 个窗口。
- 写入前检查体积不超过 `/home` 剩余空间的 10%。
- 验收：窗口数 2,915；动作总数 1,688,922，逐窗 `n_actions = 1 + n_occ + 14·L_w`；每个分片有 SHA；每行绑定的缓存分片 SHA 与 `cache_v2/WINDOWS.jsonl` 全部一致；再执行一次同一命令，全部窗口校验后跳过。
- 另核对：账本里每个窗口的动作身份序列（o、i 的 ID 与顺序）与种子 2 的账本 `/home/thsxw/cl131/formal_s20261007/ledger/` 逐窗相同。这一步只比较动作身份，不读、不比较任何模型输出的数值。
- 账本留在 241 上；取回 `HEADER.json`、索引文件与分片 SHA 清单。

## 6. T3 补充测试

与 CL143 完全相同的输入、扰动、批次位置与判读，只把 checkpoint 换成种子 3 的：423 个不满员的 S0 输入，加名单 100 个窗口的 1,400 个删除状态；三种扰动（常数填充、复制一个有效对象的历史、带种子的随机数），多个空槽一起扰动；原始与扰动输入在相同的批次位置运行，并有重复对照；首要判据是逐位相同。结果无论如何都登记；有差异不阻塞后续，只报告幅度与受影响的输入。

## 7. 交付

`REPORT_CL165.md`（按第 1–6 步分节；每节先写结论，再写数字与路径；逐项写明与种子 2 的对应结果是否同量级）、`SHA256SUMS_CL165.txt`。报告末尾单列：约束遵守情况、任何工具改动（含 diff 与测试结果）、需要裁定的事项。报告只给数字，不解释原因。

## 8. 停下报告的条件

种子 3 未正常结束或 checkpoint SHA 与 lineage 不符；任何沿用输入的 SHA 不符；不变量超出容差；没有满足选卡规则的卡；账本体积超限或动作总数不符；动作身份与种子 2 的账本不一致；需要读未来真值、confirmation 或 sealed；需要改动工具的语义（动作定义、白名单、盲态开关）。遇到不确定的数据路径、依赖版本或实验逻辑时停下，不要猜。
