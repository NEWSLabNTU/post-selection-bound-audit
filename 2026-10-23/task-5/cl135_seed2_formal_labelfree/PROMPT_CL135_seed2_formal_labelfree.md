# PROMPT CL135：种子 2 最终 checkpoint 的正式运行（只做 label-free 部分）

用户 2026-11-13 08:17（+08:00）告知："seed2已经跑完了，现在只剩seed3的进程在gpu0上面"。本任务由执行过 CL131 的会话接着做，工具用 CL131 的工具包。

`T5` = `D:\Codex\2026-10-23\task-5\`。本机只写 `T5\cl135_seed2_formal_labelfree\`。241 上只写 `/home/thsxw/cl131/`（沿用 CL131 的目录，新建子目录 `formal_s20261007/`）。

## 0. 边界（硬要求）

- **不跑任何 dev 打分**：`scoring.py`、`predictor_quality.py` 不出现在本任务里；不读 dev 的未来真值字段。登记修订稿还没冻结，dev 打分的解锁条件不具备。
- 不读、不列 confirmation 与 sealed。
- 种子 3 在 241 GPU0 上训练，种子 1 在 243 上训练：不碰它们的进程和写域。本任务只用 **GPU1**；GPU1 上若有他人进程，照常运行并在报告里列出（账号、显存），不 kill、不等待。GPU1 空闲显存不足 8 GiB 时不跑 GPU 步骤，停下报告。
- 种子 2 的写域只读：只允许 `ls`、`stat`、`tail`、`sha256sum` 和只读复制一个 checkpoint 文件。
- 评估配置一律：`float32_matmul_precision = highest`，确定性算法开启，`CUBLAS_WORKSPACE_CONFIG=:4096:8`。
- dev 输入只用 CL133 的新 dev H5：`/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`，SHA `ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa`（33,678 条记录，ego 2,915 条）。旧 dev H5 只在第 6 步的对照里读。
- 其余常设约束不变：每次连服务器先 `nvidia-smi`；不用 sudo；不安装任何东西；SSH 用密钥加 `-o BatchMode=yes`；不向已存在的终端发送输入；只删除本任务自己创建的文件。

## 1. 确认种子 2 已正常结束，取最终 checkpoint

1. 只读确认：训练进程已退出；有运行结束记录；`RUN_LINEAGE.jsonl` 有 1 行 run_start + 100 行 checkpoint_complete，prev 链连续；`checkpoints/` 下 epoch 001–100 齐全、无 `.part`。stderr 尾部没有 error 或 Traceback。
2. 核对"冻结的 checkpoint 取哪一个"：按训练配置与已签的登记（A1 无验证、`monitor=None`），应为最后一个 epoch（epoch 100）。如果你读到的登记写的不是这样，停下报告，不要自己选。
3. 把 epoch 100 的 checkpoint 只读复制到 `/home/thsxw/cl131/formal_s20261007/ckpt/`，算 SHA，必须等于 lineage 最后一行的 `checkpoint_sha256`。不符就删掉自己的副本并停下报告。
4. 记录种子 2 的总训练时长、最后一个 epoch 的 loss 均值与学习率（只读日志，只报读到的值）。

## 2. 7b-T 测速窗口名单

按 V1.2 §4.3 的原规则生成，输入只用 `T5\cl131_post_seed2_tools\phase_b\results\b8_241\out\LW_WINDOWS.csv`（SHA `b2b21a64…`，先核对）：
- 取 L_w ≥ 1 的 dev 窗口，按 (L_w, window_id 的 UTF-8 字节序) 排序，依名次划成 4 个尽量等大的层；
- 每层按 `SHA256("swap-throughput-v1|"+window_id)` 的十六进制升序取前 min(25, 层大小) 个；
- 写出名单文件并算 SHA。**名单的 SHA 要在任何测速或账本前向之前写进报告。**
先在 `T5` 以及 `D:\Codex\NewsLab RTX5090\` 下全文搜索 `swap-throughput-v1`：如果找到训练前已经生成并写定哈希的名单，用那份，并报告两份是否相同。

## 3. 全量输入缓存

- 用 CL131 的 `cache_build`，对全部 2,915 个窗口，从新 dev H5 和 `dev_cl133` 下的场景构建，输出到 `/home/thsxw/cl131/formal_s20261007/cache/`。只用 CPU，单进程，`nice -n 19`。
- 开始前按 REPORT_CL131_B.md §8 列的四项核对输入。
- 验收：2,915 个窗口全部有张量（不应再有 `no_h5_record`）；T1 对全部窗口逐位通过；N_w、L_w 与 `LW_WINDOWS.csv` 逐窗一致；工具打印的"实际打开过的 H5 字段"都在白名单内。任一项不过，停下报告。
- 缓存里的 ego 锚点速度 v0（只依赖历史）导出一份逐窗表，供以后分层用。

## 4. 不变量测试（最终 checkpoint，GPU1）

在第 2 步名单的窗口上运行 T1–T5、置换不变性、批次组成翻转。判读：
- T5：轨迹最大差 ≤ 1e-5 m，模态分数差 ≤ 1e-6，Top-1 槽位相同；
- 置换与批次翻转：轨迹最大差 ≤ 1e-3 m 且 Top-1 槽位相同。
报告每项的最大差、出现最大差的窗口、Top-1 是否有变化。任一项超出容差：**停下报告，不进入第 5 步之后的任何步骤**。

## 5. 7b-T 正式测速（GPU1）

- 在第 2 步名单的窗口上，流式枚举各窗全部动作，分别记录：输入构造、读盘（冷/暖）、GPU 前向、结果写入的耗时，以及峰值显存。批大小 64、128、256、512 从小到大，第一次 OOM 即停并记录。
- 用 `LW_WINDOWS.csv` 的逐窗动作数外推 dev 全量耗时（按 L_w 层的实测速率）；confirmation 只给外推并写明假设。全部标【估计】。
- 报告测速时 GPU1 上的其他进程。这一步不查看、不汇总任何模型输出的数值。

## 6. 403 条并列顺序记录的对照（GPU1）

- 清单：`T5\cl133_dev_to_241_and_783\MAP_TIE_ORDER_403_RECORDS.csv`（SHA `af0c2735…85dc`，先核对）。
- 对这 403 条记录，分别从新 dev H5 和旧 dev H5（`…/dev_cl133/data/h5/dev-v1-autobot-full/0.h5`，SHA `3b1639a8…944c`）读**输入字段**（白名单内），用最终 checkpoint 各做一次 S0 前向，比较两次输出。
- 判读用置换容差（≤ 1e-3 m 且 Top-1 相同）。报告最大差与超出容差的记录数。超出不阻塞第 7 步，但要单列。
- 如果现有工具不能直接读非 ego 中心的记录，可以写一个最小脚本（只做"读白名单字段 → `_forward` → 比较"），存进本任务目录并给出 SHA；只为它写必要的一两项测试。

## 7. 全量动作账本（label-free，GPU1）

- `cl131.ledger`，全部 2,915 个窗口，`--matmul-precision highest --batch-size 128 --store full`，输出到 `/home/thsxw/cl131/formal_s20261007/ledger/`。批大小固定为 128，不按测速结果改。
- 写入前检查体积不超过 `/home` 剩余空间的 10%。
- 验收：窗口数 2,915；动作总数与公式一致（Σ(1+n_del+K·L_w)，并给出与 A6 的 1,691,721 的关系）；每个分片有 SHA；再执行一次同一命令，全部窗口校验后跳过。
- 账本留在 241 上；取回索引文件（`LEDGER.jsonl` 之类）与分片 SHA 清单，不取回分片本体。

## 8. 交付

`REPORT_CL135.md`（按第 1–7 步分节；每节先写结论，再写数字与路径）、`SHA256SUMS_CL135.txt`。报告末尾单列：约束遵守情况、任何工具改动（含 diff 与测试结果）、需要用户裁定的事项。

## 9. 停下报告的条件

种子 2 未正常结束或 checkpoint SHA 与 lineage 不符；冻结 checkpoint 的选取规则与本文件不一致；新 dev H5 或任何输入的 SHA 不符；缓存验收不过；不变量超出容差；GPU1 空闲显存不足；账本体积超限；需要读未来真值、confirmation 或 sealed；需要改动工具的语义（动作定义、白名单、盲态开关）。
