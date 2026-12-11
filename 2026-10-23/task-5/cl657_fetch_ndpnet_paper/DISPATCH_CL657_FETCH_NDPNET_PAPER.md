# CL657 派发：取回轨迹预测 NDPNet 的论文原文并存到指定位置（给 Codex）

级别 0 - 写错的代价是存进一篇不对的文章，把关时再认错一次；恢复途径是换一个文件名重新下载。
Action: read-only
写于 2026-11-27 20:30，主审查会话。收件：Codex。输入：本文件与 NDPNet 仓库的 README [C01]。写入目标：下面第 2 节点名的两个新文件，别的文件一律不动。下游：审查会话用论文核对 NDPNet 的训练配置与朝向损失。可能的花费：一次下载；不连服务器，不读任何数据集、标签与分数。

## 1 要找的是哪一篇

- 仓库 `https://github.com/HuaHu-yizhou/NDPNet`，本机克隆在 `T5\cl649_three_model_tech_survey\repos\NDPNet`，README 写明它是一篇 CVPR 2026 论文的官方实现。
- 论文题目与下载地址都以 README [C01] 里的引用条目和 Paper 徽章链接为准，由你从 README 原文读出，不要凭印象搜同名文章。
- 目前 `refs\` 里的 `NDPNet paper.pdf` [C02] 是另一篇同名的图像分类文章，放错了。不要删它、不要改名、不要覆盖。

## 2 要做的事

1. 下载 README 的 Paper 徽章指向的 PDF，存为 `T5\cl649_three_model_tech_survey\refs\NDPNet_CVPR2026_Hu_paper.pdf`。
2. 同一页面若有补充材料（supplementary）的 PDF，一并存为同目录下的 `NDPNet_CVPR2026_Hu_supp.pdf`；没有就在记录里写没有。
3. 写一份记录 `T5\cl649_three_model_tech_survey\refs\NDPNet_CVPR2026_Hu_FETCH_RECORD.txt`，内容：实际下载的地址、下载时间（看钟）、每个文件的 SHA-256 与页数、PDF 首页提取出的题目与作者一行。

## 3 验收性质

- 首页题目与 README 引用条目里的 title 一致（忽略大小写与换行）。不一致就不算完成。
- 作者第一位的姓与 README 引用条目的第一作者一致。
- `NDPNet paper.pdf` 的摘要在你动手前后相同 [C02]。

## 4 停下来报告的情况

- 徽章地址打不开：可以改用 arXiv 或 CVF 开放获取页上题目逐字相同的版本，并在记录里写明用的是哪个来源、是会议版还是预印本。题目逐字相同的版本找不到就停下报告，不要用相近的文章顶替。
- 需要登录、付费或验证码：停下报告。
- 目标文件名已存在：不覆盖，停下报告。

## 5 不要做的事

不要总结、评价或分析论文内容，不要改仓库与其他任何文件，不要加额外的测试或脚本。交付就是上面两到三个文件，加一句话回报各文件的路径与 SHA-256。

```claims
C01 | sha | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | ad7d17057016201b317d4789fbaccbb4fc85926bb3524d23461151bfa80f0994
C02 | sha | T5\cl649_three_model_tech_survey\refs\NDPNet paper.pdf | 50199dc33c9b7bd715ddf2088fcaf663a7d708567206bc157a16ae5a59ab2b9a
```
