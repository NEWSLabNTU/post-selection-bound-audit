# S5 未能核实的条目（2026-11-10）

## 书目信息未核实或有出入
| 卡片 | 未核实的点 | 现状 |
|---|---|---|
| S5-01 Krypton | SIGMOD 2019 全文（方法细节、实验图表、精确模式在 CPU/GPU 上各自的加速倍数、是否讨论 GPU 批量遮挡） | 两个 PDF 来源（adalabucsd TR、NSF PAR）WebFetch 只取回二进制流；本机没有 PDF 渲染工具，按边界不安装。"最多 5× 精确 / 35× 近似"取自 TODS 扩展版摘要页，不是 SIGMOD 版正文。 |
| S5-03 Sharir & Anandkumar | 发表处 | arXiv 页未列会议。搜索结果里有 icml.cc/virtual/2023/28279，未打开，不知是主会还是研讨会。 |
| S5-06 AttriBoT | 正式发表处；正文末尾约 8,000 字符 | arXiv 页只见预印本信息。 |
| S5-07 ContextCite | 会议 | "NeurIPS 2024" 为 [记忆]；arXiv 页未列。 |
| S5-08 Yuan et al. | 会议；FP32 分歧比例 | 搜索结果里有 neurips.cc 2025 的 poster 与 oral 页面，未打开。摘要工具报告正文"2.2%"与表 9"5.80%"（同一模型、MATH500）说法不一致，未能判定是口径不同还是读取误差；引用前需主代理对照原表。 |
| S5-09 AutoBots | 会议 | "ICLR 2022" 为 [记忆]；arXiv 页未列。 |
| S5-10 Wayformer | 会议 | "ICRA 2023" 为 [记忆]；arXiv 页未列。 |

## 通用限制
- 全部网页是经 WebFetch 的摘要式回答读取的。S5-06、S5-07、S5-08 卡片里的数字（节号、表号、相关系数、倍数）没有逐字对照原文表格，主代理抽查时应重开核对。
- S5-02、03、04、05、09、10、11 只读了 arXiv 摘要页，正文未读。

## 源码与确定性部分未核实的点
- 本机读的 UniTraj 源码副本（`readonly_consumer_binding_20261026\originals\project\unitraj\`）是否与服务器上训练/评估实际使用的版本逐字一致，未核对。
- nuPlan 重训所用的实际配置（max_num_agents、max_num_roads、past_len、`remove_outliers`、`masked_attributes`）未核对；卡片里用的是该副本 `configs\` 下的默认值。
- `torch.set_float32_matmul_precision('medium')` 会启用 TF32：这一对应关系是 [记忆]，本次打开的 Numerical accuracy 页没有提这个函数名（只提了 `torch.backends.cuda.matmul.fp32_precision`）。评估脚本是否带这一设置，未核对。
- `nn.TransformerEncoderLayer` 在 eval 模式下是否走 fast path（会改变内部计算路径）：未核对。训练日志里的警告显示 nested tensor 因 `batch_first` 不为 True 而未启用（`cl121_trainspeed_241\REPORT_CL121.md` 第 125–128 行），fast path 的其余条件未查。
- 可缓存比例（AutoBot 约 30%，Wayformer 约 49%–60%）是按乘加次数手算的【估计】，没有 profiler 实测。
- 没有找到前向推理的实测吞吐；找到的 848.7 样本/秒等是训练吞吐，且测速数据集与评估窗口规模是否一致未核对。Wayformer 没有任何实测吞吐。
- 批量前向与逐个前向在我们模型上的实际差异量级、近平局（Top-1 与 Top-2 模态概率接近）的占比：没有数据。
