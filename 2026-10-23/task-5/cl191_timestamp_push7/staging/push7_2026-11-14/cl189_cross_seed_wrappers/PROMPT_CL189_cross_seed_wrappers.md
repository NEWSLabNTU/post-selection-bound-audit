# CL189：跨种子分析脚本的包装脚本（只用种子 2、3，不碰种子 1）与种子 2、3 checkpoint 中转

执行方：做过 CL168、CL172、CL176 的 Claude Code 会话；没有的话开新会话，先读这三份报告。审查方派发，2026-11-14；用户 18:04 同意。不启动多代理工作流。

目的：CL185（`T5\cl185_seed1_consistency_review\REPORT_CL185.md`，35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156）指出 `cl168_cross.py` 与 `cl176_cross.py` 写死了种子 2、3 的取值（甲 E-A1、E-A2）。CL183 v2（`T5\cl183_seed1_cross_seed_and_slices\PROMPT_CL183_seed1_cross_seed_and_slices.md`，01e55ebf4a67810e977a197dad140c1544d98df631ffb66ca002df9acd7090ea）§0 要求为它们写包装脚本。本任务把这一步提前到种子 1 训练结束之前，只用种子 2、3 的数据完成并冻结；CL183 派发时直接用这里冻结的包装脚本。

`T5` = `D:\Codex\2026-10-23\task-5\`。

## 0. 绑定（开工前逐个核 SHA-256，不符即停）

- `T5\cl168_cross_seed_s2_s3\cl168_cross.py`：ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902
- `T5\cl176_cross_seed_additivity\cl176_cross.py`：20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d
- `T5\cl172_additivity_and_cheap_estimators\cl172_run.py`：33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449
- `cl172_analysis.py`：60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f；`cl172_sampler.py`：e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08
- `cl152_desc.py`：072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59；`stat_inference.py`：f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df；城市表：8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df
- 登记修订稿补充说明 5：ee328110028539bb990c8b8a0f80e653db92c9a123360d21bc3a77c5d795b18c；补充说明 6：a4c6ea02658b71235dac9a874181b68ae86903753c13e86f16faae764adaf3d0
- 输入数据：两个原脚本 `REGISTERED` 里绑定的文件（CL168：种子 2、3 的 `actions.csv`、`windows.csv`；CL176：两份 CL169 逐动作存储与窗口表），路径照原运行。

## 1. 先读，再写

1. 读 `cl168_cross.py`、`cl176_cross.py`、`cl172_run.py` 及它们调用的模块，列出**每一个**种子专属的写死取值（输入 SHA、路径、种子标识、方向键与方向解析、对账目标、计数目标如 `SAME_A_TARGET=193`、阈值如 `M_MM`），写明文件与行号，记入 `WRAPPER_BINDING.md`。CL185 §4.2 已列出一部分（CL168 第 32–45、442–454、474 行；CL176 的 `TARGET`、`SAME_A_TARGET`、`SEED`、`DIRS`、第 336 行的方向解析等），对照它补齐遗漏。
2. `cl172_run.py`：初读看来种子由命令行传入、只绑定采样器 SHA。若确认没有种子专属的写死取值，就不写包装，在 `WRAPPER_BINDING.md` 写明依据（行号）；若有，照第 2 节同样处理。
3. `M_MM`（= 0.01 × 种子 2 的 S0，CL168 表 4 第 2 项，事后指定）做成包装脚本的参数。种子 1 两对用什么值由 CL183 决定，本任务不定；测试用原值。

## 2. 包装脚本的要求

- 一个原脚本对应一个包装脚本：`wrap_cl168.py`、`wrap_cl176.py`。**原脚本不改、不复制改写**；包装脚本导入原模块后只替换第 1 节列出的取值，然后调用原脚本的入口。计算代码一行不碰。
- 命令行参数：两颗种子的标识、各自的输入文件路径、对账目标的来源文件路径、提供期望 SHA 的 SHA 清单文件路径。**数字一律从已交付的文件读取（全精度，按列名取值），不手填**：
  - CL168 的 H̄ 与 H̄^del：各种子描述量的 `T1_B1.csv`（种子 2：CL152；种子 3：CL167）。
  - CL176 的迁移均值与 `SAME_A_TARGET`：该种子对的 CL168 输出（`T3_oracle_transfer.csv`、`T4_supplement_posthoc.csv`）；自迁移目标：两颗种子的 `T1_B1.csv`。
  - 输入 SHA 的期望值：从交付该输入的任务的 SHA 清单文件读取（种子 2、3 用 CL151、CL167、CL169 的清单），运行时重算输入 SHA 并比对，不一致以非零退出。
- 方向键与方向解析由种子标识生成，不再写死 `'20261007 -> 20261008'` 之类的字符串。
- 每次运行把替换的全部取值及其来源（文件路径、文件 SHA、列名）写进输出目录的 `WRAPPER_VALUES.json`。

## 3. 测试（全部通过才冻结；先本机合成，再 241 真实数据）

1. **回放**：用种子 2、3 的输入与来源文件运行两个包装脚本，输出与原交付（CL168 `results/out/`、CL176 `results/`）逐字节相同。运行时间戳、用时之类的字段除外，逐个列出被排除的字段名。
2. **改错**：复制一份来源文件到临时目录，改错一个对账目标，包装脚本以非零退出码停止，且不写结果文件。
3. **角色互换（CL168）**：把种子 2、3 的位置对调运行。表 1、表 2 的值与原交付相同；表 3 两行对调后数值相同；表 4 各项按方向对调后相同。逐项比对，容差 0。这一项检验种子 1 放在第一个位置时没有残留的写死顺序。
4. **角色互换（CL176）**：同理，2→3 与 3→2 对调、2→2 与 3→3 对调后，各项数值相同，容差 0。

测试失败时不改原脚本、不放宽判据，停下报告。

## 4. 种子 2、3 的 checkpoint 中转到本机（供备份仓库）

从 241 只读复制种子 2、3 正式训练第 100 个 epoch 的 checkpoint 到本机 `T5\cl189_cross_seed_wrappers\ckpt\`。路径与 SHA 以 `REPORT_CL149`（种子 2）与 `REPORT_CL166`（种子 3）的记录为准；种子 3 应为 2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381。复制后重算 SHA，与记录不符即停。不改服务器上的任何文件。

## 5. 访问记录

在 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 末尾，按已有条目的格式追加两条，并报告追加后文件的完整 SHA：

- 补记：审查方 2026-11-14 17:4x 在本机读 CL152、CL167 的 `results/out/window_quantities.csv`，在 L_w ≥ 32 的 1,445 个窗口上重算 `Hdel_top1`、`H_top1`、`H_same` 的三级聚合均值（种子 2：36.6317 / 78.9971 / 68.5028 mm；种子 3：33.8237 / 83.5433 / 68.1783 mm）。用途：论文 §6.2 选项数对齐比较的数值溯源。不读真值，不调用预测器。
- 本任务：回放与角色互换测试查看了由种子 2、3 的 dev 标签算出的量。用途：包装脚本验收。

## 6. 规则

- 241：每次部署前先 `nvidia-smi`；只用 CPU（`CUDA_VISIBLE_DEVICES` 置空，`nice -n 19`）；只写新目录 `/home/thsxw/cl131/cl189_wrappers/`。SSH 经 `phase_b/ssh_log.py`，密钥加 `BatchMode=yes`。不连 243。
- 不碰种子 1 的任何文件；不读真值；不解锁；不读、不列 confirmation 与 sealed；不改、不删任何已有文件（访问记录只追加）。
- 本机只写 `T5\cl189_cross_seed_wrappers\` 与访问记录的追加。
- 停止条件：任一绑定 SHA 不符；回放不是逐字节相同；发现只替换取值解决不了的写死逻辑；任何歧义。停下报告，不猜。

## 7. 交付

`REPORT_CL189.md`（写死取值清单、四项测试结果、两个 checkpoint 的 SHA、访问记录追加后的 SHA）、`WRAPPER_BINDING.md`（包装脚本、测试与原脚本的 SHA）、包装脚本与测试、`SHA256SUMS_CL189.txt`。回复里给出 `REPORT_CL189.md` 与 `WRAPPER_BINDING.md` 的完整 SHA-256。
