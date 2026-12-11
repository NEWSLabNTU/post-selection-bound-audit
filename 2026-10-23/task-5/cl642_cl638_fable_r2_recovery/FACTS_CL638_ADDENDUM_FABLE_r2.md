# CL642 事实清单补充：Fable 第二次调用的完整报告已从原始响应里恢复；与 Codex 一份在 B 题上的比较

级别 1 - 写错的代价是阶段性讨论用到一条不对的事实；讨论时对照两份报告原文即可纠正。
Action: none
写于 2026-11-24 00:26，审查方，skills 发布 `T5\cl635_skills_release_active`。本文件补充 `T5\cl639_cl638_survey_gate\FACTS_CL638_FOR_STAGED_DISCUSSION_r2.md` [C07]，不改它。不需要第三次调用。

## 1 恢复

- Fable 在接口的沙箱里写文件用的是工具调用，调用的参数原样留在保存的原始响应里 [C04]：一次建文件（全文）、一次九处替换、一次把两张表改成列表、一次生成检索日志。
- 我照原顺序重放这四步，脚本是 `recover_r2_03.py` [C03]（前两版各停在自己的一处问题上，没有写出文件，保留不改）。
- 报告：重放结果 24536 字节，等于沙箱自己打印的字节数。可以当作 Fable 写的那份报告用 [C01]。
- 检索日志：部分恢复 [C02]。沙箱里第二次请求期间的一份小日志（2305 字节）没有传回，所以少 3 次检索、4 次抓取的条目（恢复出 39 次检索、44 次抓取，沙箱自己数的是 42 与 48）。这 7 次调用本身在原始响应里看得到，少的是日志里的时刻。

## 2 B 题：UniTraj 之外、有公开检查点的预测器

| 数据集 | Codex 一份 | Fable 一份 | 我的判断 |
|---|---|---|---|
| WOMD | NDPNet，给了仓库与模型页两个链接，估计约一周 [C06] | 没找到任何公开的非 UniTraj 检查点 [C05] | 不一致。一边是带链接的发现，一边是检索没找到；以 Codex 的为线索。我打开了模型页：仓库存在，许可是 Apache-2.0，说明页是空的，看不出检查点在哪个数据集上训练。“检查点是 WOMD 上训练的”目前只有 Codex 对仓库说明的读数，定第三个模型前要有人把说明与文件读一遍 |
| Argoverse 2 | QCNet、Forecast-MAE、HPTR、Snapshot、两个多项式模型 | QCNet、Forecast-MAE、HPTR、Snapshot；另列 DeMo | 四个重合；HPTR 的许可 Codex 读到是 CC BY-NC 4.0，Fable 没读到类型 |
| nuPlan | PLUTO 一个，标为规划器的边界情形 | PlanTF、PLUTO、Diffusion Planner，都是规划器，各约一周；公开的 PlanTF 检查点不用自车历史 | 一致：两份在 nuPlan 上都只找到规划器，没有预测检查点 |

Fable 另提醒一点：Argoverse 2 的评分对象是数据集指定的焦点对象，不是自车；我们的对象是自车。用 AV2 的检查点时这是一处差别。

## 3 Fable 这一份新增的事实（除注明外都是它的读数，我没有核）

1. Beyond Accuracy 公开的逐场景分数，五个模型都是在 32 个槽位的输入上做的，AutoBot 也是；也就是它的 AutoBot 是 31 个周围对象，不是我们的 14 个。它的 AutoBot 是否也按 32 槽训练，不知道（全文打不开）。
2. UniTraj 的论文说 nuPlan 没有官方的预测用训练与验证划分，只用于跨城市研究。这解释了为什么找不到公开的 nuPlan 预测检查点。
3. Waymo 现行条款里有一条允许非商业地公开训练好的权重并附声明；HPTR、SMART 等仓库说不能公开。条款何时生效不知道。
4. C 题新增一条运动预测之外的先例，这一条我自己打开核过（读了页面的前一半左右）：Sustainability 18(21) 10735，“From Complementarity to Selectability”。选择的是两个检索库里用哪一个；它用交叉拟合的事后最优（在一轮上选、在另一轮上计分），表观空间因此减少 14%，为 0.1067；实际部署的混合方案实现了其中不到 1%；另有随机分组对照，10、25、50 组时的乐观偏差为 0.0320、0.0427、0.0747。
5. 另一条只读到摘要：arXiv 2610.10368，在 32 个候选里逐项选择，与输入无关的对照程序给出的事后最优空间反而高于真实程序。

## 4 对论文写法的影响

- “在运动预测里，没有人对输入选择的事后最优做过选择偏差修正，也没有人用过安慰剂未来”：两份调查都没有找到反例，这句话的范围是运动预测，可以保留。
- “安慰剂未来”：两份在任何领域都没有找到。
- “对事后最优做交叉拟合或随机对照”这个做法本身在别的领域已有（第 3 节第 4、5 条，加上此前已知的 H. Gao 等与 Romano 等）。论文要引用它们，不能把修正事后最优这个想法写成我们首创；我们的贡献是把它用到预测器的输入选择上，并加上安慰剂未来。
- 第 3 节第 1 条给了一个可以写的差别：对方的 AutoBot 结果是在 31 个周围对象的输入上得到的，与我们的 14 个不是同一设置，两边的数不能直接并排比较。写之前要先核它的数据说明页。

## 5 留到阶段性讨论的事

原清单第 4 节的三件事不变。这一份只在第一件上加一条前提：若第三个模型选 NDPNet，先核它的检查点确实是 WOMD 上训练的。

```claims
C01 | sha  | T5\cl642_cl638_fable_r2_recovery\REPORT_CL638_FABLE_r2_RECOVERED.md | 0aff2d942fa56bfa152ac81ade2c50cbb6c555216d9cf7d02884ea8b6738924d
C02 | sha  | T5\cl642_cl638_fable_r2_recovery\SEARCH_LOG_CL638_FABLE_r2_PARTIAL.json | fc694792e6da3243ca17283d7fe77c045d99838ea9ef39c29d669d9536d8e38c
C03 | sha  | T5\cl642_cl638_fable_r2_recovery\recover_r2_03.py | b5a977bdfeffa0816b7ad4e007b4ada8c521889fae62afba93aff6ff9126f5a3
C04 | sha  | T5\cl638_feasibility_survey_fable\RESPONSE_CL638_FABLE_r2_cont1_RAW.json | f1cac8b94b3919cd033ee493b4cf4a107e53c6f711e07cea2d1348d58ad88d02
C05 | line | T5\cl642_cl638_fable_r2_recovery\REPORT_CL638_FABLE_r2_RECOVERED.md | 68 | contains "I found no public non-UniTraj checkpoint"
C06 | line | T5\cl638_feasibility_survey_codex\REPORT_CL638_CODEX.md | 39 | contains "NDPNet"
C07 | sha  | T5\cl639_cl638_survey_gate\FACTS_CL638_FOR_STAGED_DISCUSSION_r2.md | f7ad71d48605b5ffea3ac4fb40b9d670b345c341bed4980c72f9a2b99b3ba3d1
```
