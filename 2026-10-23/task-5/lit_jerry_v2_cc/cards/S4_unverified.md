# S4 未能核实 / 书目存疑条目（2026-11-10）

## U-01 When Attribution Patching Lies: Diagnosis and a Second-Order Correction
- 作者（按 NeurIPS 虚拟页）：Luyang Zhang, Jialu Wang
- 出处：NeurIPS 2026 poster（neurips.cc/virtual/2026/poster/154919，本次打开，只有摘要）
- 状态：只核实了虚拟页摘要。OpenReview（forum id 9z06SMMtXu）返回浏览器验证页，未绕过；未找到 arXiv 版本；无任何数字可引。
- 摘要要点（转述）：提出可靠性分数、误差界、以及只需额外一次反向的 Hessian-向量积二阶修正；把主要误差归于下游网络的非线性而不是被 patch 组件处的局部曲率；覆盖 124M–9B 的五个模型族。
- 与我们的关系：题目与"一阶近似何时失效"直接相关，若能读到全文可能升为 A。建议主代理在 S7 滚雪球时再试一次公开来源。

## U-02 Molchanov et al. 2019 的会议信息
- arXiv abs 页（1906.10771）未列会议；CVF open access 页返回 403。"CVPR 2019" 为 [记忆]，本次未核实。

## U-03 HotFlip: White-Box Adversarial Examples for Text Classification（Ebrahimi, Rao, Lowd, Dou；arXiv 1712.06751）
- 本次打开了 ar5iv 正文，但页面未显示会议（[记忆] ACL 2018）。
- 正文没有"一阶估计 vs 逐个精确评估"的精度数字，只有攻击成功率；因此未做卡片，仅在 S4-13 的脉络中提及。

## U-04 MIB: A Mechanistic Interpretability Benchmark（Mueller et al.；arXiv 2504.13151，ICML 2025）
- 只读了 abs 页摘要。摘要称 attribution 与 mask optimization 方法在回路定位上最好，但未给一阶法相对精确 patching 的具体数字；全文未读，未做卡片。

## U-05 需主代理对照 PDF 复核的数字
- S4-05（Molchanov 2017）表 1：抽取工具提示列对齐错乱，AlexNet/ImageNet 行未读出；已录入的 Spearman 值（0.77 / 0.73 / 0.81；跨层 0.37 / 0.14；ℓ2 归一化 0.75 / 0.73 / 0.78）需复核。
- S4-06（Molchanov 2019）表 1：列头有歧义（0.955 / 0.968 / 0.275 对应哪一列）。
- S4-16（EAP-GP）：表 1 与表 4 的 Greater-Than 数字不一致（论文内部）。
- S4-13（GCG）：正文 55% 与表 1 的 57%（LLaMA-2 harmful string）不一致（论文内部）。
- S4-02（AtP*）：定量结果只在图中，本次未读图，无法给出假阴性率或相关系数的数值。

## U-06 部分书目字段为 [记忆]
- S4-01 博客年份（页面只显示 "Feb 4"）。
- S4-09 的 NeurIPS 2022（来自检索结果摘要，论文集页未亲自打开）。
- S4-12 Integrated Gradients 的作者与会议（ar5iv 抽取未返回；abs 页未打开）。
- S4-13 GCG、S4-15 Zhang & Nanda 的正式发表会议。
- S4-14 的 CVPR 2022 仅依据 arXiv 注释（CVF 页 403）。
