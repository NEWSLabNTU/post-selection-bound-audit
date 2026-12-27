# 补充检索报告：范围 1 未得到答复的 32 条检索式

Tier 0 - 若有错，（a）的措辞要改；重跑这些检索即可 [N01]。
Action: read-only

写于 2026-12-24 00:29，会话「深度查新（同先验修正）」。依据补充件一 [C01] 和本件的验收计划 [C02]。两份已交付的文件没有改动 [C08][C09]。

“没找到”指在下面列出的检索范围里没有见到，不等于“确认没有” [N02]。没有读到正文的，不说它“没有做” [N02]。编号 S-A、S-B、S-C 是这一次的新卡片，与首次报告的编号分开 [N02]。

## 一　结论

**对（a）的答复没有变化：仍然没找到。**补跑之后，在轨迹与运动预测里，没有见到一篇把选对象、选邻居或选上下文，与“用同样信息直接修正输出”放在一起比较 [C04]。

补跑的结果 [C04][C05][C06]：

- 32 条检索式全部得到了答复，去重后返回 2442 篇 [C05][C10]。
- 其中 84 篇已在首次交付的记录里；1574 篇在领域外；346 篇在领域内，但与两侧做法无关；438 篇要打开正文 [C05]。
- 要打开的里面，读到正文 276 篇（含补充件点名的 RetroMotion 一篇，它不是检索带回的），没有拿到正文 163 条（含点名的三条）[C04]。要打开的 438 条里，有 3 条是同一篇的另一个链接或评审页，并进了那一篇 [C04]。
- 读过正文的：两侧都有数字的 25 篇（A 级 1，B 级 17，C 级 7）；没有做这种比较的 196 篇；不进分母的 55 篇 [C04]。

与（a）最接近的新论文 [C04]：

- **S-B01，DeFeeNet**（Xiaoning Sun，CVPR 2023），三维人体运动预测 [C04]。同一份“上一轮预测误差”，一臂送进预测器，一臂只加在输出上，正文也说明了为什么不能只改输出 [C04]。它不是（a）要找的：送进去的是误差，不是对象的选择；预测器也不是固定的，所以是 B 级 [C04]。
- **S-A01，Plans Are Not Executions**（Danqi Zhao，2026），自动驾驶规划，按口径为 A 级 [C04]。它换的是自车的候选轨迹，不是场景里的对象 [C04]。

首次报告（b）里写着：轨迹与运动预测里没有 A 级，驾驶规划有一篇，是 A24 [C08]。现在驾驶规划里多了 S-A01 一篇，轨迹与运动预测里仍然没有 A 级 [C04]。原报告没有改 [C08]。

仍不清楚的 [C04]：

- 题目与（a）最接近的，还是首次报告里的那篇邻居选择（Peisen Yang，doi:10.5281/zenodo.23266553）[C04][C08]。这次 Q20 又带回了它；页面仍写着文件封存到 2027 年 10 月 9 日，读不到正文，不定级 [C04]。
- 主会话按题名和摘要又挑出 17 篇比较接近、也读不到正文的，一起列在第六部分 [C04]。没有正文的一共 163 条 [C04]。

## 二　原报告（a）节里当时没有得到答复的四条

原报告把下面四条与得到答复的检索式列在一起，没有注明当时没有答复 [C08]。现在四条都已答复 [C06]。

| 位置 | 原报告里的写法 | 编号 | 补跑后的状态 |
|---|---|---|---|
| （a） | `(…) AND (abs:"post-hoc" OR abs:"post-processing" OR abs:"test-time" OR abs:"inference time")` | Q02 | 没有答复：arXiv 61；OpenAlex 没有答复（429） [C06] |
| （a） | `select neighbours versus correct output of frozen trajectory predictor` | Q26 | 已答复：arXiv 0（逐词都要出现）；arXiv 509520（任一词出现，按相关度）；Crossref 1098716 [C06] |
| （a） | `neighbour selection trajectory prediction compared with residual refinement of outputs` | Q22 | 已答复：arXiv 0（逐词都要出现）；arXiv 1047116（任一词出现，按相关度）；Crossref 1670831 [C06] |
| （a） | `where should information enter a frozen driving planner input or output` | Q32 | 已答复：arXiv 0（逐词都要出现）；arXiv 680432（任一词出现，按相关度）；Crossref 3540256 [C06] |

## 三　32 条检索式逐条

说明 [C06]：

- 带字段名的检索式（abs、ti、id 开头的）按原样发给 arXiv，命中数是满足全部条件的篇数，返回的全部看过 [C06]。
- 自然语言的检索式发给 Crossref、Semantic Scholar、arXiv 和 Zenodo，另做一次网页检索 [C06]。Crossref 和 Zenodo 的命中数很大，是因为只要出现其中一个词就算命中；看的是按相关度排在前面的部分：Crossref 与 arXiv 各前 50 条，Zenodo 前 25 条 [C06]。
- 逐词都要出现的 arXiv 检索多数是零命中，这是检索方式造成的，不能当作“没有相关论文” [N02]。
- OpenAlex 和 Semantic Scholar 仍然限流（429），按约定关闭了这两个渠道，命中数留空，没有记成零 [C06]。
- “新打开”是这条检索式带回、这次新读到正文的篇数；同一篇可以由几条检索式带回，篇名在附录 A [C04]。

| 编号 | 检索式 | 渠道、状态与命中数 | 新打开 |
|---|---|---|---|
| Q01 | `(abs:"trajectory prediction" OR abs:"motion forecasting" OR abs:"motion prediction" OR abs:"trajectory forecasting") AND (abs:frozen OR abs:"model-agnostic" OR abs:"plug-and-play") AND (abs:residual OR abs:correction OR abs:refine)` | arXiv 13；OpenAlex 没有答复（429） | 3 [C06] |
| Q02 | `(abs:"trajectory prediction" OR abs:"motion forecasting" OR abs:"trajectory forecasting") AND (abs:"post-hoc" OR abs:"post-processing" OR abs:"test-time" OR abs:"inference time")` | arXiv 61；OpenAlex 没有答复（429） | 34 [C06] |
| Q03 | `(abs:"trajectory prediction" OR abs:"motion prediction" OR abs:"trajectory forecasting") AND (abs:"prediction error" OR abs:"prediction errors" OR abs:"past errors") AND (abs:online OR abs:correct* OR abs:compensat*)` | arXiv 17；OpenAlex 没有答复（429） | 13 [C06] |
| Q04 | `(abs:pedestrian OR abs:crowd) AND abs:"trajectory prediction" AND (abs:"post-processing" OR abs:"without retraining")` | arXiv 2 | 2 [C06] |
| Q05 | `(abs:pedestrian OR abs:crowd) AND abs:trajectory AND abs:collision AND (abs:"post-processing" OR abs:"post-hoc" OR abs:"test-time")` | arXiv 3 | 0 [C06] |
| Q06 | `(ti:trajectory OR ti:motion) AND abs:frozen AND abs:"matched control"` | arXiv 3 | 0 [C06] |
| Q07 | `abs:trajectory AND abs:diffusion AND abs:guidance AND abs:conditioning AND (abs:traffic OR abs:pedestrian OR abs:driving)` | arXiv 26 | 14 [C06] |
| Q08 | `aircraft trajectory prediction error correction wind input post-processing machine learning` | arXiv 0（逐词都要出现）；arXiv 1162222（任一词出现，按相关度）；Crossref 850913；Semantic Scholar 没有答复（429）；Zenodo 744391；网页检索返回 10 个链接 | 10 [C06] |
| Q09 | `all:KnowMTP AND all:motion AND all:trajectory AND all:prediction AND all:input AND all:agent AND all:filter AND all:model-agnostic` | arXiv 0 | 0 [C06] |
| Q10 | `collaborative forecasting infrastructure predictions fused with ego predictions output-level versus input-level` | arXiv 0（逐词都要出现）；arXiv 477382（任一词出现，按相关度）；Crossref 886119；Semantic Scholar 没有答复（429）；Zenodo 3007794；网页检索返回 10 个链接 | 6 [C06] |
| Q11 | `collision avoidance post-processing deep learning pedestrian trajectory prediction` | arXiv 0（逐词都要出现）；arXiv 968702（任一词出现，按相关度）；Crossref 6510100；Semantic Scholar 没有答复（429）；Zenodo 657159；网页检索返回 10 个链接 | 24 [C06] |
| Q12 | `collision avoidance post-processing deep learning pedestrian trajectory prediction social force hybrid` | arXiv 0（逐词都要出现）；arXiv 1107359（任一词出现，按相关度）；Crossref 848425；Semantic Scholar 没有答复（429）；Zenodo 1032290；网页检索返回 10 个链接 | 25 [C06] |
| Q13 | `collision refinement trajectory prediction test-time optimization of predicted trajectories neighbors` | arXiv 0（逐词都要出现）；arXiv 907253（任一词出现，按相关度）；Crossref 129649；Semantic Scholar 没有答复（429）；Zenodo 6123589；网页检索返回 10 个链接 | 33 [C06] |
| Q14 | `frozen trajectory predictor residual correction plug-and-play` | arXiv 0（逐词都要出现）；arXiv 304830（任一词出现，按相关度）；Crossref 895882；Semantic Scholar 没有答复（429）；Zenodo 3101390；网页检索返回 10 个链接 | 7 [C06] |
| Q15 | `guided diffusion trajectory prediction test-time guidance versus conditioning controllable traffic simulation` | arXiv 0（逐词都要出现）；arXiv 1308573（任一词出现，按相关度）；Crossref 215734；Zenodo 564228；网页检索返回 10 个链接 | 18 [C06] |
| Q16 | `id:2608.17882 OR id:2608.10413 OR id:2606.06311 OR id:2502.16589 OR id:2008.07519` | arXiv 5 | 0 [C06] |
| Q17 | `KnowMTP motion trajectory prediction input agent filter model-agnostic` | arXiv 0（逐词都要出现）；arXiv 755496（任一词出现，按相关度）；Crossref 4843338；Zenodo 500162；网页检索返回 10 个链接 | 35 [C06] |
| Q18 | `late fusion versus early fusion cooperative trajectory prediction comparison` | arXiv 0（逐词都要出现）；arXiv 649713（任一词出现，按相关度）；Crossref 4769606；Zenodo 581740；网页检索返回 10 个链接 | 8 [C06] |
| Q19 | `map information input versus map-based post-processing motion forecasting off-road drivable area` | arXiv 0（逐词都要出现）；arXiv 905500（任一词出现，按相关度）；Crossref 1161267；Zenodo 1351794；网页检索返回 10 个链接 | 7 [C06] |
| Q20 | `motion forecasting frozen refinement retrieval context selection` | arXiv 0（逐词都要出现）；arXiv 582414（任一词出现，按相关度）；Crossref 1778097；Zenodo 413329；网页检索返回 10 个链接 | 6 [C06] |
| Q21 | `motion forecasting online map drivable area post-processing constraint` | arXiv 0（逐词都要出现）；arXiv 643041（任一词出现，按相关度）；Crossref 5493161；Zenodo 744904；网页检索返回 10 个链接 | 8 [C06] |
| Q22 | `neighbour selection trajectory prediction compared with residual refinement of outputs` | arXiv 0（逐词都要出现）；arXiv 1047116（任一词出现，按相关度）；Crossref 1670831；Zenodo 6215051；网页检索返回 10 个链接 | 26 [C06] |
| Q23 | `physics-guided residual on frozen trajectory predictor constant velocity base` | arXiv 0（逐词都要出现）；arXiv 1192828（任一词出现，按相关度）；Crossref 4581326；Zenodo 3875929；网页检索返回 10 个链接 | 13 [C06] |
| Q24 | `pretrained trajectory predictor adapter prompt frozen backbone new domain` | arXiv 0（逐词都要出现）；arXiv 989776（任一词出现，按相关度）；Crossref 5378512；Zenodo 1672646；网页检索返回 10 个链接 | 4 [C06] |
| Q25 | `previous prediction errors feedback trajectory prediction self-correction online error compensation` | arXiv 0（逐词都要出现）；arXiv 833987（任一词出现，按相关度）；Crossref 830441；Zenodo 579928；网页检索返回 10 个链接 | 15 [C06] |
| Q26 | `select neighbours versus correct output of frozen trajectory predictor` | arXiv 0（逐词都要出现）；arXiv 509520（任一词出现，按相关度）；Crossref 1098716；Zenodo 6104983；网页检索返回 10 个链接 | 17 [C06] |
| Q27 | `test-time repulsion post-processing collision pedestrian trajectory forecasting pretrained model` | arXiv 0（逐词都要出现）；arXiv 1422815（任一词出现，按相关度）；Crossref 322361；Zenodo 889850；网页检索返回 10 个链接 | 23 [C06] |
| Q28 | `ti:"Learning Through Retrospection" AND abs:trajectory` | arXiv 1 | 0 [C06] |
| Q29 | `traffic rules neural trajectory predictor rule-based post-hoc Bayesian fusion robustness out-of-distribution` | arXiv 0（逐词都要出现）；arXiv 617445（任一词出现，按相关度）；Crossref 511153；Zenodo 4562353；网页检索返回 10 个链接 | 3 [C06] |
| Q30 | `trajectory prediction nearest neighbor retrieval baseline copy future` | arXiv 0（逐词都要出现）；arXiv 720364（任一词出现，按相关度）；Crossref 2143308；Zenodo 492412；网页检索返回 10 个链接 | 14 [C06] |
| Q31 | `vessel trajectory prediction residual correction error compensation model two-stage` | arXiv 0（逐词都要出现）；arXiv 1647159（任一词出现，按相关度）；Crossref 333467；Zenodo 1074763；网页检索返回 10 个链接 | 27 [C06] |
| Q32 | `where should information enter a frozen driving planner input or output` | arXiv 0（逐词都要出现）；arXiv 680432（任一词出现，按相关度）；Crossref 3540256；Zenodo 5640536；网页检索返回 17 个链接 | 6 [C06] |

## 四　新卡片

判定口径没有改动 [C07]。五个条件 c1 至 c5 和级别的含义与首次报告相同，对 c4、c5 的两处解释也相同 [C07][C08]。行号指存档原文 `out2\fulltext\<键>\text.txt` 的行 [C04]。每一张都由两个子代理先后读过正文（S-C04 只有首读；S-B04 的首读由主会话做），再由主会话打开原文核对所引的表 [C11]。

### A 级（1 张）

#### S-A01　Plans Are Not Executions: Adapting Frozen World-Model Planners to Controller-Induced Execution Shift

- 标识：Danqi Zhao；2026；arXiv；arXiv:2610.22041；<https://arxiv.org/abs/2610.22041> [C20]
- 核实状态：读过正文（存档 `out2\fulltext\w1825`）　领域：自动驾驶规划（冻结的世界模型规划器，NAVSIM） [C20]
- 预测器是否冻结：冻结。规划器、世界模型和打分头都不动，候选集也相同（行 824-827）。 [C20]
- 输入侧做法：把送进世界模型的计划轨迹换成控制器实际会走出的轨迹。 [C20]
- 输出侧做法：计划轨迹不动，修正世界模型预测出的未来隐变量，再交给冻结的打分头；另有一臂只校准最后的候选分数。 [C20]
- 是否共用同一份信息或打分器：是。两侧用同一个冻结打分头，决策时都只有计划、自车状态和控制器的少量支持样本。有一处没写明：换输入那一臂的“预测执行轨迹”从哪里来；输出侧的小模块还用了训练时的分数标签。 [C20]
- 比较目的（转述）：引言和方法写明，执行信息应当用来调整预测出的未来，计划轨迹应留作输入（行 12-20、115-120、139-145）；结果段说，换输入的对照支持“保留计划、调整未来”这个做法（行 1088-1090）。c5 依据这几句。 [C20]
- 结果：Table II（行 854-878），十个没见过的控制器，全集 / 低分子集的规划分：冻结原样 87.976 / 32.038；把计划换成预测的执行轨迹再输入 88.024 / 36.528；计划不变、修正输出 88.589 / 46.128。Table III（行 1097-1133）：只校准候选分数 88.184 / 40.327。 [C20][N11]
- 级别：A。c1 至 c5：是、是、是、是、是。与第 2 节设定的差别：改的是自车的候选轨迹，不是场景里的对象；输出侧修的是隐变量和候选分数。 [C20]
- 备注：两位读者都判 A。都提醒：从严看，文中没有直接问“不改输入能不能拿到同样收益”，那样是 B。 [C20]

### B 级，预测人、车、船或飞机的运动（11 张）

#### S-B01　DeFeeNet: Consecutive 3D Human Motion Prediction with Deviation Feedback

- 标识：Xiaoning Sun；2023；CVPR 2023；网页；<https://openaccess.thecvf.com/content/CVPR2023/papers/Sun_DeFeeNet_Consecutive_3D_Human_Motion_Prediction_With_Deviation_Feedback_CVPR_2023_paper.pdf> [C21]
- 核实状态：读过正文（存档 `out2\fulltext\w2312`）　领域：三维人体运动预测 [C21]
- 预测器是否冻结：没有固定。基础预测器与反馈模块一起训练（行 847-848）。 [C21]
- 输入侧做法：把上一轮预测的误差编码后并入预测器，参与下一轮预测（行 275-282）。 [C21]
- 输出侧做法：用同一份上一轮误差算出一个修正量，直接加到已经完成的预测上（DeFee-corr，行 1094-1101）。 [C21]
- 是否共用同一份信息或打分器：是。两臂用同一份上一轮误差，决策时都能得到。 [C21]
- 比较目的（转述）：专门做这组对照，说明“放进预测流程”与“在输出上加残差”有本质区别，并说后者达不到前者的提高（行 1091-1109）。 [C21]
- 结果：Table 5（行 1110-1128），BABEL 第二轮平均误差，三个骨干依次为：不用反馈 0.4221、0.4673、0.3925；反馈送进预测器（两种写法）0.3945/0.3923、0.4150/0.4224、0.3640/0.3613；同一反馈只加在输出上 0.4187/0.4122、0.4472/0.4603、0.3838/0.3892。 [C21][N12]
- 级别：B（缺 c2）。c1 至 c5：是、否、是、是、是。与第 2 节设定的差别：送进去的是误差反馈，不是对象的选择；信息从特征支路进入，观测本身没有改。 [C21]
- 备注：同时有 D 级性质的主张：正文认为给人体运动的预测加残差向量不合适（行 206-227）。六种组合里输出修正都有一点帮助，但只拿到一小部分收益。 [C21]

#### S-B02　Forecast-PEFT: Parameter-Efficient Fine-Tuning for Pre-trained Motion Forecasting Models

- 标识：Jifeng Wang；2026；IEEE T-ITS (arXiv:2407.19564v2)；arXiv:2407.19564；<https://arxiv.org/abs/2407.19564> [C22]
- 核实状态：读过正文（存档 `out2\fulltext\w2376`）　领域：车辆与行人轨迹预测 [C22]
- 预测器是否冻结：部分。编码器冻结；只调解码器的那一臂，解码器是新初始化的，只用提示的那一臂保留了预训练的解码器。 [C22]
- 输入侧做法：给冻结的预训练预测器加学到的提示向量。 [C22]
- 输出侧做法：编码器不动，只调预测头。 [C22]
- 是否共用同一份信息或打分器：是。同样的微调数据和观测。 [C22]
- 比较目的（转述）：与其他领域的参数高效微调方法比较（行 823-831）。 [C22]
- 结果：Table III（行 894-962），AV2 验证集 minADE/minFDE/MR：只调解码器 0.905/1.982/0.327；再加浅层提示 0.852/1.814/0.286；再加深层提示 0.843/1.793/0.281；论文方法 0.696/1.351/0.173。Table VI 首行只用提示 0.775/1.56/0.223（行 1323-1326）。 [C22][N13]
- 级别：B（缺 c5，c2、c3 部分）。c1 至 c5：是、部分、部分、是、否。与第 2 节设定的差别：提示是学出来的向量，不是挑选场景里的对象；调预测头也不是对成品预测做修正。 [C22]
- 备注：补充件点名的一篇。Table III 里加提示的几行都连着解码器一起调，是叠加关系。 [C22]

#### S-B03　Where are you heading? Dynamic Trajectory Prediction with Expert Goal Examples

- 标识：He Zhao；2021；ICCV 2021；网页；<https://vision.eecs.yorku.ca/publications/ZhaoWildesICCV21.pdf> [C23]
- 核实状态：读过正文（存档 `out2\fulltext\w2364`）　领域：行人轨迹预测 [C23]
- 预测器是否冻结：部分。照抄那一臂不经过预测器；“不给目标”的那一臂是否重训，原文未明说。 [C23]
- 输入侧做法：从训练集里检索相似轨迹，用它的终点改写观测轨迹再输入（行 400-422）。 [C23]
- 输出侧做法：不经过预测器，直接照抄检索到的那条轨迹的未来（行 900-904）。 [C23]
- 是否共用同一份信息或打分器：部分。同一个轨迹库、同一条观测；但完整方法用 20 个目标取最好，照抄只用最像的一条。 [C23]
- 比较目的（转述）：说明预测器和检索各自的作用（行 897-904）。 [C23]
- 结果：ADE/FDE。ETH-UCY 平均：检索到的目标送进预测器 0.17/0.33（行 702）；直接照抄检索到的轨迹 1.34/1.81；不给目标 0.35/0.65（行 961-979）。SDD（像素）：7.69/14.38、32.35/46.46、16.35/20.65。 [C23][N14]
- 级别：B（缺 c5，c2、c4 部分）。c1 至 c5：是、部分、是、部分、否。与第 2 节设定的差别：输入侧加的是检索到的目标点，不是对象的选择。形式与首次报告的 B002 相同。 [C23]

#### S-B04　RetroMotion: Retrocausal Motion Forecasting Models are Instructable

- 标识：Royden Wagner；2025；arXiv（v2，CVPRW 2026）；arXiv:2505.20414；<https://arxiv.org/abs/2505.20414> [C24]
- 核实状态：读过正文（存档 `out2\fulltext\n_retromotion`）　领域：车辆与行人轨迹预测（WOMD） [C24]
- 预测器是否冻结：是。同一个训练好的模型，推理时改（行 658-662、741-744）。 [C24]
- 输入侧做法：把改过的单体预测送回模型，由联合解码器重新解码。改的是模型的中间结果，不是观测。 [C24]
- 输出侧做法：同一条改过的轨迹直接当作答案。 [C24]
- 是否共用同一份信息或打分器：是。同一条指令、同一组改过的轨迹。 [C24]
- 比较目的（转述）：检验模型会不会让指令适应场景（行 745-751）；直接执行只作参照。 [C24]
- 结果：Table 4（行 755-802），同一条转弯指令，重叠率 / 留在道路内的比例。左转：直接执行 0.23/0.64，送回模型再解码 0.18/0.85。右转：0.21/0.76、0.18/0.91。 [C24][N15]
- 级别：B（缺 c5，c3 部分）。c1 至 c5：是、是、部分、是、否。与第 2 节设定的差别：改的是对一个目标轨迹的指令，不是对象的选择；只比了重叠率和是否留在道路内，没有比预测误差。 [C24]
- 备注：补充件点名的一篇。级别较勉强：也可以看成同一个细化步骤的前后对照，那样就不算。 [C24]

#### S-B05　Pedestrian Trajectory Prediction Using Dynamics-based Deep Learning

- 标识：Honghui Wang；2024；arXiv 2309.09021；arXiv:2309.09021；<https://arxiv.org/abs/2309.09021> [C25]
- 核实状态：读过正文（存档 `out2\fulltext\w0231`）　领域：行人轨迹预测 [C25]
- 预测器是否冻结：没有固定，四种组合各自训练（行 415-431）。 [C25]
- 输入侧做法：用估计出的终点平移整条观测轨迹，再送进网络（行 357-370）。 [C25]
- 输出侧做法：把同一个估计终点作为动力系统的吸引点，由它把网络输出变成速度（行 288-329、396-399）。 [C25]
- 是否共用同一份信息或打分器：是。两处用同一个终点估计器给出的终点。 [C25]
- 比较目的（转述）：部件消融，说明两个部件各贡献多少（行 699-715）。 [C25]
- 结果：Table II（行 638-683），五个场景平均 ADE/FDE，20 次取最好：原模型 0.26/0.53；只改输入 0.25/0.51；只用在输出 0.21/0.40；两处都用 0.20/0.39。 [C25][N16]
- 级别：B（缺 c2、c5，c3 部分）。c1 至 c5：是、否、部分、是、否。与第 2 节设定的差别：用的是估计的终点，不是对象的选择；输出侧是一起训练的输出层，不是对成品预测的修正。 [C25]
- 备注：四种组合齐全：只改输入的收益小，只用在输出的收益大。 [C25]

#### S-B06　RAPID: Route-Conditioned Diffusion for Controllable Motion Generation

- 标识：Wenxing Lan；2026；arXiv (AAAI 2027 format)；arXiv:2612.12293；<https://arxiv.org/abs/2612.12293> [C26]
- 核实状态：读过正文（存档 `out2\fulltext\w0115`）　领域：多车轨迹生成（给定路线） [C26]
- 预测器是否冻结：没有固定，路线作条件与路线作引导是不同的生成模型。 [C26]
- 输入侧做法：把参考路线作为条件送进扩散模型。 [C26]
- 输出侧做法：模型输入不变，把同一条路线写成可求导的目标，在采样过程中引导（行 1499-1520）；另有不经过网络直接由路线生成的一臂。 [C26]
- 是否共用同一份信息或打分器：是。各方法共用同一条目标路线（行 1655-1657）。 [C26]
- 比较目的（转述）：正文主张路线应直接作为输入，因为采样时引导又慢又依赖手写目标（行 89-102、115-118）；没有问只引导够不够。 [C26]
- 结果：Table 2（行 709-743），AV2 验证集，路线符合率 / 越界率：路线作输入条件 0.998 / 0.523%；同一路线只在采样时引导，两个已有模型分别为 0.868 / 4.995% 和 0.891 / 6.641%。Table 9（行 2026-2046）：由路线和观测直接拼出轨迹、不经过去噪网络，minADE 3.830；完整方法 2.492。 [C26][N17]
- 级别：B（缺 c2、c5）。c1 至 c5：是、否、是、是、否。与第 2 节设定的差别：用的是路线，不是对象的选择；引导发生在生成过程里。 [C26]

#### S-B07　SD-RouteFusion: Ego-Trajectory Prediction with SD-Map Route Conditioning

- 标识：Sviatoslav Voloshyn；2026；arXiv；arXiv:2607.01139；<https://arxiv.org/abs/2607.01139> [C27]
- 核实状态：读过正文（存档 `out2\fulltext\w0490`）　领域：自车轨迹预测 [C27]
- 预测器是否冻结：没有固定，每一行都是单独训练的模型。 [C27]
- 输入侧做法：把导航路线作为额外输入做早期融合。 [C27]
- 输出侧做法：由门控在两条已完成的预测里挑一条；另有沿同一路线匀速行驶的直接作答。 [C27]
- 是否共用同一份信息或打分器：是。图像、运动状态和路线相同；路线由真值终点反推，各臂一样。 [C27]
- 比较目的（转述）：比较路线该怎样融合，说路线有错时在成品之间挑选比早期混合好（行 616-630）。 [C27]
- 结果：Table II（行 633-706），8 秒 ADE/FDE：不给路线 2.19/5.58；路线作输入 1.96/4.51；末端在两条预测之间选择 1.82/4.32；沿路线匀速、不经过网络 5.10/12.02。 [C27][N18]
- 级别：B（缺 c2、c5，c3 部分）。c1 至 c5：是、否、部分、是、否。与第 2 节设定的差别：用的是导航路线；被挑选的两个分支都已看过路线，并与门控一起训练。 [C27]

#### S-B08　Incorporating Navigation Context into Inland Vessel Trajectory Prediction: A Gaussian Mixture Model and Transformer Approach

- 标识：Kathrin Donandt；2024；FUSION 2024；arXiv:2406.02344；<https://arxiv.org/abs/2406.02344> [C28]
- 核实状态：读过正文（存档 `out2\fulltext\w0483`）　领域：内河船舶轨迹预测 [C28]
- 预测器是否冻结：没有固定，各变体单独训练；直接作答的一臂不含网络。 [C28]
- 输入侧做法：把按河段统计出的位置和速度密度作为额外输入（行 717-719、807-815）。 [C28]
- 输出侧做法：不经过网络，保持与最近密度峰的偏差不变，直接外推（行 749-755）。 [C28]
- 是否共用同一份信息或打分器：是。同一组混合高斯模型。 [C28]
- 比较目的（转述）：把它列为不用深度学习的基线（行 723-737）。 [C28]
- 结果：同一张表（行 662-692），五分钟误差 平均/终点（米）：不给密度 18.03/29.34；密度作输入 15.14/23.79；由密度直接作答 29.71/48.30；匀速 24.91/43.48。 [C28][N19]
- 级别：B（缺 c2、c5）。c1 至 c5：是、否、是、是、否。与第 2 节设定的差别：用的是历史统计，不是对象的选择。这条直接作答比匀速还差，可以看成普通基线。 [C28]

#### S-B09　Improved context-sensitive transformer model for inland vessel trajectory prediction

- 标识：Kathrin Donandt；2023；IEEE ITSC 2023；arXiv:2406.02771；<https://arxiv.org/abs/2406.02771> [C29]
- 核实状态：读过正文（存档 `out2\fulltext\w1757`）　领域：内河船舶轨迹预测 [C29]
- 预测器是否冻结：没有固定，各变体单独训练（行 416-418、452-453）。 [C29]
- 输入侧做法：把运动特征改写成相对典型航线和典型速度的偏差（行 271-318）。 [C29]
- 输出侧做法：不经过网络，把观测到的平均偏差沿同一条典型航线外推（行 581-585）。 [C29]
- 是否共用同一份信息或打分器：是。同一份典型航线和典型速度。 [C29]
- 比较目的（转述）：结论说统计加外推已经预测得不错，学偏差的模型更好（行 671-676）；没有问不改输入行不行。 [C29]
- 结果：Table III（行 517-569），10 分钟误差（米）。多瑙河：不用统计 107.34，换河道坐标 80.44，按典型航线改写输入 48.02，只用统计外推 52.36。莱茵河：93.88、52.46、41.17、46.89。 [C29][N20]
- 级别：B（缺 c2、c5，c3 部分）。c1 至 c5：是、否、部分、是、否。与第 2 节设定的差别：用的是历史统计，不是对象的选择；输入改写的同时，输出坐标也跟着变。 [C29]
- 备注：只用统计就去掉了大部分误差。 [C29]

#### S-B10　Generative Aircraft Trajectory Prediction with Flow Matching Conditioned on Air Traffic Control Transcription

- 标识：Alex Zongo；2026；arXiv:2612.19422v2；arXiv:2612.19422；<https://arxiv.org/abs/2612.19422> [C30]
- 核实状态：读过正文（存档 `out2\fulltext\w1084`）　领域：飞机轨迹预测 [C30]
- 预测器是否冻结：没有固定，不给指令的模型是另外训练的。 [C30]
- 输入侧做法：把管制员指令作为条件送进预测器。 [C30]
- 输出侧做法：不经过预测器，用固定的反应延迟和变化率把同一条指令变成轨迹（行 1062-1070）。 [C30]
- 是否共用同一份信息或打分器：部分。同一条指令标签，但它由真实未来的终点取整得到（行 867-872）；规则只看当前状态，预测器还看历史。 [C30]
- 比较目的（转述）：规则一臂用来说明，指令已知时学习运动过程仍有帮助（行 1070-1071、1240）。 [C30]
- 结果：Table 3（行 1195-1223），60 秒 ADE/FDE（米）：不给指令 435/1,166；指令作条件 215/545；同一指令按固定规则直接推出轨迹 399/940。 [C30]
- 级别：B（缺 c2、c5，c4 部分）。c1 至 c5：是、否、是、部分、否。与第 2 节设定的差别：用的是指令，不是对象的选择。 [C30]

#### S-B11　Target-Guided Trajectory Generation for Controllable Traffic Scenarios

- 标识：Jacob Bredin；2025；Master's thesis, Chalmers / Univ. of Gothenburg；网页；<https://odr.chalmers.se/bitstreams/de030344-533c-45a1-bc3f-81d2629eada9/download> [C31]
- 核实状态：读过正文（存档 `out2\fulltext\w2424`）　领域：交通场景轨迹生成（扩散模型，指定目标点） [C31]
- 预测器是否冻结：是。同一份权重，两种用法。 [C31]
- 输入侧做法：把目标点编码后作为条件送进模型。 [C31]
- 输出侧做法：输入不变，在去噪过程中朝同一个目标点做梯度引导；另有对成品轨迹的优化，只叠加在上面两种之后。 [C31]
- 是否共用同一份信息或打分器：是。同样的目标点和场景。 [C31]
- 比较目的（转述）：问怎样引导得更准、更快（行 684-700）；结论是输入条件不增加推理时间，与引导合用最好（行 4895-4990）。 [C31]
- 结果：同一份权重（Table 5.3.3 与 5.3.5，行 2250-2256、2362-2368），与目标点的最小距离 中位数/平均（米）：目标只用来引导 1.15/12.8；目标作输入 1.19/9.91。Table 5.7.2（行 4490-4586）里两者都用为 0.877。 [C31][N21]
- 级别：B（缺 c5，c3 部分）。c1 至 c5：是、是、部分、是、否。与第 2 节设定的差别：是可控生成，不是预测；用的是指定的目标点，不是对象的选择；引导发生在生成过程里。 [C31]
- 备注：硕士论文，2025。 [C31]

### B 级，检索带回、但预测的不是它们未来的轨迹（6 张）

这几篇按同一口径定级，与（a）的关系更远 [C04]。

#### S-B12　GLANCE-LT: Human Planning-Aware Modelling for Long-Term Pedestrian Crossing Prediction

- 标识：Leonardo Vinkestijn；2026；arXiv 2611.37512；arXiv:2611.37512；<https://arxiv.org/abs/2611.37512> [C32]
- 核实状态：读过正文（存档 `out2\fulltext\w1196`）　领域：行人是否过街的预测 [C32]
- 预测器是否冻结：没有固定，每种提示都重新训练适配器（行 903-905）。 [C32]
- 输入侧做法：把行为线索和自车速度写进视觉语言模型的提示。 [C32]
- 输出侧做法：提示不变，把成品分数与另一个几何模型的分数加权平均（行 384-385、494-496）。 [C32]
- 是否共用同一份信息或打分器：部分。两路看同样的 16 帧，自车速度两边都用；其余线索只有提示里有。 [C32]
- 比较目的（转述）：问末端融合之后线索还有没有用，回答是有（行 929-932）；没有把只改输入与只改输出直接对比。 [C32]
- 结果：5.5 节（行 918-932），提前 4 秒的 F1：不给线索 0.31；线索写进提示 0.55；不给线索、只在末端与另一个模型的分数加权 0.62；两者都用 0.66。 [C32][N22]
- 级别：B（缺 c2，c4、c5 部分）。c1 至 c5：是、否、是、部分、部分。与第 2 节设定的差别：预测的是过不过街，不是轨迹；不给线索的融合与另一个模型单独使用一样好。 [C32]
- 备注：首读判“没有做”，复核判 B；两侧的数字在同一小节，按口径从宽记 B。 [C32]

#### S-B13　Structured Machine Theory of Mind from Agent Trajectories

- 标识：Nigel F. Doering；2026；TMLR 10/2026；arXiv:2611.07208；<https://arxiv.org/abs/2611.07208> [C33]
- 核实状态：读过正文（存档 `out2\fulltext\w1108`）　领域：行人目的地预测（仿真街区，24 个地点） [C33]
- 预测器是否冻结：没有固定，每个模型单独训练。 [C33]
- 输入侧做法：把同一个人的过往路径作为额外输入。 [C33]
- 输出侧做法：不经过网络，用同样的过往记录按次数给目的地排序。 [C33]
- 是否共用同一份信息或打分器：部分。过往记录相同，但直接作答不看当前路径，网络还多看五条近期路径。 [C33]
- 比较目的（转述）：次数一行用来说明当前路径在偏好之外还有信息（行 468-471）。 [C33]
- 结果：Table 1（行 479-541），看到 25/50/75/100% 路径时的准确率：只看当前路径 12.50/25.83/40.42/42.50；加上同一人的过往路径 17.36/26.32/38.75/41.25；按过往目的地次数直接作答 13.33（四档相同）。 [C33][N23]
- 级别：B（缺 c2、c5，c4 部分）。c1 至 c5：是、否、是、部分、否。与第 2 节设定的差别：预测的是目的地，不是轨迹；加入的是历史记录，不是对象的选择。 [C33]

#### S-B14　Spatially Conditioned Trajectory Diffusion

- 标识：Yefim Nudelman；2026；arXiv:2611.26127v1；arXiv:2611.26127；<https://arxiv.org/abs/2611.26127> [C34]
- 核实状态：读过正文（存档 `out2\fulltext\w1250`）　领域：移动机器人路径生成 [C34]
- 预测器是否冻结：没有固定，两个系统各自训练，训练数据也不同。 [C34]
- 输入侧做法：把障碍地图编码后送进去噪网络。 [C34]
- 输出侧做法：网络不看地图，只在采样时按同一张地图的距离场引导，再做平滑（行 623-625、1215-1217）。 [C34]
- 是否共用同一份信息或打分器：是。同一张地图和同样的任务。 [C34]
- 比较目的（转述）：主张把地图放进网络，从而不需要采样时引导（行 57-63、83-86）。 [C34]
- 结果：Table 1（行 644-667），一次生成的成功率（%）：地图作输入 90.5；地图只用于采样引导和事后平滑 82.3。取 64 个样本时 99.2 与 89.4。 [C34][N24]
- 级别：B（缺 c2、c5，c3 部分）。c1 至 c5：是、否、部分、是、否。与第 2 节设定的差别：是路径规划，没有别的对象要预测；用的是地图。 [C34]

#### S-B15　R2-Diff: Denoising by diffusion as a refinement of retrieved motion for image-based motion prediction

- 标识：Takeru Oba；2023；Preprint submitted to Neurocomputing; arXiv 2306.09483；arXiv:2306.09483；<https://arxiv.org/abs/2306.09483> [C35]
- 核实状态：读过正文（存档 `out2\fulltext\w1500`）　领域：机械臂动作预测 [C35]
- 预测器是否冻结：是。同一个训练好的模型；直接执行不经过它。 [C35]
- 输入侧做法：把按图像相似度检索到的动作加噪，作为扩散模型的起点。 [C35]
- 输出侧做法：不经过模型，直接执行同一条检索到的动作（行 1203-1206、1490-1492）。 [C35]
- 是否共用同一份信息或打分器：是。同一张图、同一条检索结果。 [C35]
- 比较目的（转述）：直接执行一臂用来评价检索方法（行 1203-1206）和细化的作用（行 1487-1492）。 [C35]
- 结果：Table 9（行 1927-1940），平均成功率（%）：检索到的动作直接执行 58.5；加噪后送进扩散模型 62.9。换成按真值挑的检索，60.6 与 70.4（行 1905-1918）。 [C35][N25]
- 级别：B（缺 c5）。c1 至 c5：是、是、是、是、否。与第 2 节设定的差别：预测的是机械臂动作；输入侧是检索到的动作，不是对象的选择。 [C35]

#### S-B16　JEPA Guided Diffusion: Predictive Vision-Language Conditioning for Generative Traffic Forecasting

- 标识：Trinh Tra Giang Nguyen；2026；arXiv:2609.21379 (AI City Challenge 2026 Track 5)；arXiv:2609.21379；<https://arxiv.org/abs/2609.21379> [C36]
- 核实状态：读过正文（存档 `out2\fulltext\w1345`）　领域：交通视频预测（生成未来画面） [C36]
- 预测器是否冻结：是。视频生成模型冻结，采样设置相同（行 416、590-593）。 [C36]
- 输入侧做法：把送进生成模型的条件换成另一种特征加描述。 [C36]
- 输出侧做法：对生成的画面做颜色对齐、细节迁移和背景还原（行 459-525）。 [C36]
- 是否共用同一份信息或打分器：部分。都来自已观测画面，但帧数不同，描述只有输入侧用。 [C36]
- 比较目的（转述）：把新条件的作用与后处理的作用分开（行 649-653）。 [C36]
- 结果：Table 2（行 654-691），综合分：原提示 72.0975；只做输出后处理 73.4072；只换条件输入 73.5120；两者都做 75.1297。 [C36][N26]
- 级别：B（缺 c5，c4 部分）。c1 至 c5：是、是、是、部分、否。与第 2 节设定的差别：预测的是画面，没有轨迹；后处理有意不碰运动部分。 [C36]

#### S-B17　ExMR: Extremity Motion Refinement for Monocular Human Motion Capture

- 标识：Tom Wehrbein；2026；arXiv 2610.26213 (submitted to IEEE)；arXiv:2610.26213；<https://arxiv.org/abs/2610.26213> [C37]
- 核实状态：读过正文（存档 `out2\fulltext\w1494`）　领域：单目人体动作捕捉 [C37]
- 预测器是否冻结：没有固定，估计器与修正模块一起训练；只有直接替换那一臂沿用同一份权重。 [C37]
- 输入侧做法：把手部模型的特征在时间建模之前并入。 [C37]
- 输出侧做法：对估计出的关节旋转加残差，或直接用手部模型的旋转覆盖。 [C37]
- 是否共用同一份信息或打分器：是。两侧用同一个手部模型的同一次输出（行 665-668、1349-1350）。 [C37]
- 比较目的（转述）：比较证据怎样融合。 [C37]
- 结果：Table II（行 1184-1302），手部误差（毫米），三个数据集：手部特征只作输入 16.4/39.9/25.4；输入之外再修正输出 14.7/26.5/21.9；输出直接换成手部模型的结果 26.5/40.6/37.6。 [C37][N27]
- 级别：B（缺 c2、c5）。c1 至 c5：是、否、是、是、否。与第 2 节设定的差别：是从视频还原动作，不是预测未来；修正输出那一臂同时保留了输入融合。 [C37]

### C 级（7 张）

前六张靠的是口径里“输入选择的工作里设了不经过模型的对照”这一条 [C07]。为了不厚此薄彼，用脚本把判“没有做”、改过输入、又提到匀速或卡尔曼滤波的论文全部列出来，用同一条尺子看了一遍：同一个表、图或段落里，既改了输入，又把不经过模型的答案拿来对照，才算 [C04]。这样补进了 S-C04 [C04]。这一条很宽，不影响（a） [N02]。

#### S-C01　INTERACT: Interactive Planning for Autonomous Driving via Anchor-Conditioned Prediction and Trust-Region Refinement

- 标识：Aron Distelzweig；2026；arXiv；arXiv:2609.31137；<https://arxiv.org/abs/2609.31137> [C38]
- 核实状态：读过正文（存档 `out2\fulltext\w2397`）　领域：自动驾驶规划中的周围车辆预测 [C38]
- 预测器是否冻结：冻结。直接用预训练的运动模型，不重训（行 203-207）。 [C38]
- 输入侧做法：用自车候选轨迹覆盖模型输入里的自车部分。 [C38]
- 输出侧做法：不经过模型，用匀速外推代替。 [C38]
- 是否共用同一份信息或打分器：否。匀速外推不用自车意图。 [C38]
- 比较目的（转述）：专门比较打分时用哪种预测（行 1069-1116）。 [C38]
- 结果：Table III（行 993-1051），闭环得分：按自车意图改写输入 85.35（常规难例）和 89.07（变道）；相对它的差，不改输入为 +0.14 和 −4.36，匀速外推为 −1.24 和 −3.79。 [C38][N28]
- 级别：C（“不经过模型”的对照）。c1 至 c5：是、是、是、否、否。与第 2 节设定的差别：改的是自车部分，没有在周围对象之间挑选。 [C38]
- 备注：变道场景里，匀速外推比不改输入的模型还好一点，改了输入的模型最好。 [C38]

#### S-C02　Learned versus Kinematic Trajectory Prediction under Reduced Observation Frequency

- 标识：Nukhbala Gadzhiev；2026；arXiv；arXiv:2611.23198；<https://arxiv.org/abs/2611.23198> [C39]
- 核实状态：读过正文（存档 `out2\fulltext\w1244`）　领域：车辆与行人轨迹预测（Argoverse 2） [C39]
- 预测器是否冻结：是。同一个 10 Hz 网络不重训（行 199-207、377-378）。 [C39]
- 输入侧做法：把稀疏的观测补成原来的频率再输入，有三种补法。 [C39]
- 输出侧做法：不经过网络，用匀速或匀加速外推。 [C39]
- 是否共用同一份信息或打分器：是，但共用的只是同一段观测历史，没有附带信息。 [C39]
- 比较目的（转述）：比较观测频率降低时，学到的模型与运动学模型谁好。 [C39]
- 结果：Table 1（行 386-405），5/2/1 Hz 观测下的 ADE（米）：网络不变、历史插值后输入 3.12/3.47/4.18；匀速外推 4.47/4.71/5.09。3.3 节（行 536-547）：保持上一值 7.44/14.89/15.12，不处理 17.26/34.02/38.19。 [C39][N29]
- 级别：C（“不经过模型”的对照）。c1 至 c5：是、是、部分、是、否。与第 2 节设定的差别：改的是目标自己的历史，不是对象的选择；没有输出修正。 [C39]
- 备注：插值不当时，网络比匀速外推还差。 [C39]

#### S-C03　Evaluating Pedestrian Trajectory Prediction Methods with Respect to Autonomous Driving

- 标识：Nico Uhlemann；2024；IEEE (arXiv 2308.05194)；arXiv:2308.05194；<https://arxiv.org/abs/2308.05194> [C40]
- 核实状态：读过正文（存档 `out2\fulltext\w0043`）　领域：行人轨迹预测 [C40]
- 预测器是否冻结：是。各预测器不重训（行 441-444）。 [C40]
- 输入侧做法：把观测历史截短到最后一两步。 [C40]
- 输出侧做法：不经过网络，只用最后一步的位置和速度匀速外推。 [C40]
- 是否共用同一份信息或打分器：部分。与“只看一步”的一臂用同样的自身信息，网络还看邻居。 [C40]
- 比较目的（转述）：看每一步观测有多重要；匀速外推更好这件事引出了这项实验（行 588-601）。 [C40]
- 结果：Tables II、III（行 1300-1311、1384、1460-1470），12 步 ADE：Trajectron++ 看 1/2/8 步历史为 0.566/0.559/0.555；匀速外推 0.520。 [C40][N30]
- 级别：C（“不经过模型”的对照）。c1 至 c5：是、是、是、部分、否。与第 2 节设定的差别：截短的是时间，不是对象；没有输出修正。 [C40]

#### S-C04　Trajectory Prediction with Observations of Variable-Length for Motion Planning in Highway Merging Scenarios

- 标识：Sajjad Mozaffari；2023；arXiv；arXiv:2306.05478；<https://arxiv.org/abs/2306.05478> [C41]
- 核实状态：读过正文（存档 `out2\fulltext\w2128`）　领域：高速公路汇入场景的车辆轨迹预测 [C41]
- 预测器是否冻结：是。一个模型用于各种观测长度。 [C41]
- 输入侧做法：改变送进去的观测长度。 [C41]
- 输出侧做法：不经过网络，匀速外推。 [C41]
- 是否共用同一份信息或打分器：部分。共用的只是观测历史。 [C41]
- 比较目的（转述）：看观测长度的影响。 [C41]
- 结果：Fig. 5（正文行 780-788）：同一模型只看 0.4 秒观测时，仍好于匀速外推；图上没有印数值。整体见 Table I（行 675-735），exiD 数据集 5 秒误差：匀速 2.82，论文模型 1.75。 [C41][N31]
- 级别：C（“不经过模型”的对照）。c1 至 c5：是、是、部分、部分、否。与第 2 节设定的差别：改的是观测长度，不是对象。 [C41]
- 备注：只有首读，主会话看过原文；首读判“没有做”。 [C41]

#### S-C05　Forecasting Pedestrian Trajectory with Machine-Annotated Training Data

- 标识：Olly Styles；2019；arXiv:1905.03681v1；arXiv:1905.03681；<https://arxiv.org/abs/1905.03681> [C42]
- 核实状态：读过正文（存档 `out2\fulltext\w0864`）　领域：车载视角的行人位置预测 [C42]
- 预测器是否冻结：没有固定，每种输入单独训练。 [C42]
- 输入侧做法：换输入的图像类型和帧数。 [C42]
- 输出侧做法：不经过网络，用匀速或匀加速外推。 [C42]
- 是否共用同一份信息或打分器：否。外推只用过去的框，网络用图像。 [C42]
- 比较目的（转述）：表题就是比较输入类型，正文说与两种外推基线对照（行 400-414）。 [C42]
- 结果：Table I（行 438-474），均方误差：匀加速 1426；匀速 1148；单帧彩色图 1042；光流 1/5/9 帧 873、651、610。 [C42]
- 级别：C（“不经过模型”的对照）。c1 至 c5：是、否、是、否、否。与第 2 节设定的差别：换的是图像类型；论文里“预测匀速修正量”是输出的写法，与换输入分在两张表里。 [C42]
- 备注：首读判“没有做”，复核判 C。 [C42]

#### S-C06　Short-term Inland Vessel Trajectory Prediction with Encoder-Decoder Models

- 标识：Kathrin Donandt；2022；ITSC 2022 (arXiv 2024)；arXiv:2406.02770；<https://arxiv.org/abs/2406.02770> [C43]
- 核实状态：读过正文（存档 `out2\fulltext\w1774`）　领域：内河船舶轨迹预测 [C43]
- 预测器是否冻结：没有固定，加不加曲率是分别训练的模型。 [C43]
- 输入侧做法：把前方河道的曲率作为额外输入。 [C43]
- 输出侧做法：不经过网络，沿河道中线按平均速度外推（行 416-435）。 [C43]
- 是否共用同一份信息或打分器：部分。都用河道几何，但一边是曲率，一边是中线和历史速度。 [C43]
- 比较目的（转述）：说明加入曲率后短期预测更好（行 446-458）。 [C43]
- 结果：Table I（行 389-405），15 分钟误差（米）：沿河道按平均速度外推 148.57；加入前方河道曲率的两种网络 120.61 和 129.14。 [C43][N32]
- 级别：C（“不经过模型”的对照）。c1 至 c5：是、否、部分、部分、否。与第 2 节设定的差别：用的是河道信息；不加曲率的网络只有图，没有印数值。 [C43]
- 备注：级别较勉强：作者把外推当成粗略基线。 [C43]

#### S-C07　DriveTTO: Understanding Search and Selection in Test-Time Trajectory Optimization for End-to-End Driving

- 标识：Xinyao Rao；2026；arXiv:2611.29205v1；arXiv:2611.29205；<https://arxiv.org/abs/2611.29205> [C44]
- 核实状态：读过正文（存档 `out2\fulltext\w2402`）　领域：自动驾驶规划（测试时优化） [C44]
- 预测器是否冻结：冻结（行 177-180、203-205）。 [C44]
- 输入侧做法：把固定的直行指令换成观测到的指令。 [C44]
- 输出侧做法：对成品轨迹做搜索、细化、合并和重排。 [C44]
- 是否共用同一份信息或打分器：否。观测到的指令是新信息，输出侧各臂没有。 [C44]
- 比较目的（转述）：把换指令列为评测设置的消融（行 1761、2227）。 [C44]
- 结果：Table S7（行 2239-2302），345 个场景 RC/HD：原规划器 48.2/34.0；输出端搜索 52.5/38.1；换挑选规则 51.6/37.3 与 51.2/36.5；在搜索之上改用观测到的导航指令作输入 54.5/40.1。 [C44][N33]
- 级别：C（信息不同；没有只改输入的一臂）。c1 至 c5：部分、是、部分、否、否。与第 2 节设定的差别：改的是导航指令；换指令只在搜索之上做过。 [C44]

### 没有新的 D 级卡片

S-B01 正文里有 D 级性质的主张，已写在那张卡片里 [C04]。

### 两位读者看法不同、由主会话裁定的

- S-B12（GLANCE-LT）：首读判“没有做”，复核判 B，取 B [C11]。
- S-C01（INTERACT）和 S-C05（Styles，2019）：首读判“没有做”，复核判 C，取 C [C11]。
- Mix&Fix-Net（arXiv:2608.19580）：首读判 B，复核判“没有做”，取后者。它是同一个联合训练网络里逐个去掉模块的消融；同一组窗口均值和标准差用在输入还是输出，也只是其中一项 [C11]。
- Online Trajectory Prediction for Metropolitan Scale Mobility Digital Twin（Zipei Fan，2022）：首读判 B，复核判“没有做”，取后者。所谓输出侧是另一组训练好的预测器 [C11]。
- AsyncDriver（Yuan Chen，2024）：首读判“没有做”，复核判 B，取前者。直接作答的一臂是另一个学出来的预测头，属于部件消融 [C11]。
- Hidden Trajectories Don't Lie（图像分类的测试时适配）：首读判不进分母，复核判 B，取前者。它不预测轨迹或运动 [C11]。
- Interaction-Aware Diffusion for Safety-Critical Scenario Generation：两位读者都判“没有做”。图里有匀速对照，也有换掉输入的一臂，但文中没有把这两者放在一起比；从宽可以算 C [C11]。

## 五　补充件点名的五条

| 论文 | 状态 | 级别 |
|---|---|---|
| Forecast-PEFT（Jifeng Wang，IEEE T-ITS 2026，arXiv:2407.19564） | 读过正文，见 S-B02 [C04] | B [C04] |
| RetroMotion（Royden Wagner，arXiv:2505.20414） | 读过正文，见 S-B04 [C04] | B，较勉强 [C04] |
| EARefiner（Yuxi Xue，NeurIPS 2026，<https://neurips.cc/virtual/2026/poster/154766>） | 只读过摘要。OpenReview 返回验证页；会议页只有摘要，作者的代码仓库只有说明 [C04] | 不定级 [C04] |
| PIRR（Zhou，ICUS 2026，doi:10.1109/icus70319.2026.11800751） | 未能访问。IEEE 拒绝，没有找到公开副本 [C04] | 不定级 [C04] |
| Zenodo 记录 10.5281/zenodo.23009640（Peisen Yang） | 只读过摘要。文件受限；页面说明它是一份复现代码，研究按“未来是否看得全”挑评测目标会不会改变评测人群 [C04] | 不定级 [C04] |

## 六　题目比较接近、但读不到正文的

对它们没有任何判断 [C04]。这是主会话按题名和摘要挑的，附录 B 里还有别的题名带“修正”“选择”一类字样 [C04]。

- Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation（Peisen, Yang，2026-10-09），<https://doi.org/10.5281/zenodo.23266553>：只读过摘要 [C04]
- Efficacy of Early and Late Spatio-Temporal Fusion in LSTM Models for Vehicle Trajectory Prediction（Vora，2025），<https://doi.org/10.1109/itsc60802.2025.11423765>：未能访问 [C04]
- Diff-Refiner: Enhancing Multi-Agent Trajectory Prediction with a Plug-and-Play Diffusion Refiner（Zhou，2025），<https://doi.org/10.1109/icra55743.2025.11127226>：未能访问 [C04]
- ARNet: Adaptive Refinement Network Using Context Filter for Motion Forecasting（Chen，2024），<https://doi.org/10.1109/cvci63518.2024.10830267>：未能访问 [C04]
- Vehicle Trajectory Prediction Method Based on Intention-Prediction Feedback and Residual Correction（Hu，2026），<https://doi.org/10.1109/icus70319.2026.11801745>：未能访问 [C04]
- A Mamba-SSM Residual Framework for Maneuvering UAV Trajectory Prediction Under Synthetic Imperfect Observations（Wang，2026），<https://doi.org/10.1109/icus70319.2026.11801677>：未能访问 [C04]
- Refine³: A Triple-Refinement Framework for Trajectory Prediction via Directional-Dynamic Decomposition in Autonomous Driving（Liu，2026），<https://doi.org/10.2139/ssrn.6115036>：未能访问 [C04]
- PG-RDM: Physics-Guided Residual Diffusion Model for Multimodal Vehicle Trajectory Prediction（Li，2026），<https://doi.org/10.1016/j.physa.2026.132248>：未能访问 [C04]
- RECUP Net: RECUrsive Prediction Network for Surrounding Vehicle Trajectory Prediction with Future Trajectory Feedback（Kim，2020），<https://doi.org/10.1109/itsc45102.2020.9294381>：未能访问 [C04]
- Temporal lane filtering and guided refinement for multimodal trajectory prediction in autonomous driving（Bharilya，2027），<https://doi.org/10.1016/j.neucom.2026.135899>：未能访问 [C04]
- Lane-driven and goal-focused refinement transformer for multimodal trajectory prediction（Bharilya，2027），<https://doi.org/10.1016/j.inffus.2026.104640>：未能访问 [C04]
- CR-LSTM: Collision-prior Guided Social Refinement for Pedestrian Trajectory Prediction（Su，2021），<https://doi.org/10.1109/iros51168.2021.9636722>：未能访问 [C04]
- TrajDiffRefine: refinement of spatio-temporal stochastic trajectory prediction via diffusion（Tan，2025），<https://doi.org/10.1007/s10489-025-06805-7>：未能访问 [C04]
- CORTEX: Cooperative Occlusion- Resilient Trajectory Execution via Request-Aware V2I Fusion（Daneshvar，2026），<https://doi.org/10.1109/access.2026.3734682>：未能访问 [C04]
- CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift（Peisen, Yang，2026-10-09），<https://doi.org/10.5281/zenodo.23261309>：只读过摘要 [C04]
- Selective Few-Shot Test-Time Residual Correction for Frozen Forecast Generators（Yudistira，2026），<https://doi.org/10.2139/ssrn.6741277>：只读过摘要 [C04]
- An Intelligent Trajectory Prediction Algorithm for Reentry Glide Vehicles Based on Physics‐Informed Constraints and Prediction Error Compensation（He，2026），<https://doi.org/10.1155/ijae/3161844>：只读过摘要 [C04]
- Polynomial Regression-Augmented End-to-End Planner for Trajectory Prediction（Fenollosa, Saúl，2025-07-16），<https://doi.org/10.5281/zenodo.15979382>：只读过摘要 [C04]

没有正文的 163 条全部列在附录 B [C04]。原因：

- IEEE，连续三次拒绝，没有再逐篇请求：53 条 [C04]
- 页面能打开，但没有正文：41 条 [C04]
- 网站拒绝或返回验证页：36 条 [C04]
- AIAA，连续三次拒绝，没有再逐篇请求：14 条 [C04]
- SSRN，连续三次拒绝，没有再逐篇请求：7 条 [C04]
- 网站没有答复：6 条 [C04]
- ACM，连续三次拒绝，没有再逐篇请求：2 条 [C04]
- IEEE（10.23919 开头），连续三次拒绝，没有再逐篇请求：1 条 [C04]
- 补充件点名的三条，原因见第五部分 [C04]

检索带回的 160 条里，154 条按题名在 arXiv 找过公开副本，其余 6 条的题名太短或不是论文题名，没有找；题目最接近的 19 篇另做了网页检索 [C03]。

## 七　怎样核对的

- **筛选。**2442 篇里，先用词表分出领域内外；词表之外的，由一个子代理按题名复看；领域内的，由五个子代理逐篇看题名和摘要；拿不准的一律打开 [C05]。
- **首读。**读到正文的由子代理读方法、实验和结果表，记下看过的表和行号；RetroMotion 由主会话读 [C04]。
- **复核。**另外七个子代理专门找反例，看了 91 篇：首读判“做了”的全部、两侧都沾边却判“没有做”的 38 篇、只沾一侧或不进分母的每七篇抽一篇共 30 篇，以及 RetroMotion [C11]。有首读结论的 90 篇里，83 篇结论和级别相同，7 篇不同 [C11]。抽出来的这 30 篇里，有 1 篇复核意见不同，主会话维持首读 [C04][C11]。
- **没有复核到的。**其余只沾一侧、判“没有做”或不进分母的论文，结论来自一位读者；主会话看过这些记录的说明，没有逐篇重读原文 [C04]。
- 子代理共 30 个：筛选 6 个，首读 17 个，复核 7 个。任务书全文在 `out2\records\briefs`，每份都有“不再请求这个网址”那一条 [C17][C18]。
- 时间：2026-12-23 23:17 收到补充件，写完时间见开头 [N03]。

## 八　与补充件不同的地方

- **看过门的脚本。**补充件要求过门，但没有把门的工具写进范围。为弄清过门规则，主会话看了 `T5\cl958_reviewer_tools_v6\r3` 里的脚本，没有改动 [C12]。答复一说明这是范围的缺口，并补上了访问范围 [C45]。
- **过门被拒三次。**第一次缺一行新旧脚本的说明 [C49]。第二次有五条按行号绑定的声明对不上，另有 23 条 N 标记的种类名不对、一行缺标记 [C50]。我停下来问，答复一同意改好重过 [C45]。第三次缺一行说明：绑定的 `renumber.txt` 旁边有一份故意弄错的副本的输出，被当成了新版 [C54]。改了什么：
  - 五条声明只改行号，由规则换算，没有用搜索：C26 从 743 到 739，C27 从 667 到 660，C31 从 2256 到 2251，C34 从 662 到 654，C38 从 1019 到 1016 [C46]。其余按行号绑定的声明用同一规则复查，行号不变 [C46]。被引的存档字节不变 [C46]。
  - 23 条 N 标记的种类名改成 `nocode`；引用检查输出的两行在第一个分号处截断，让标记落在同一句 [C50]。
  - 本节、第九部分和声明清单为此加了几行。命令扫描重做了一次，C13 的摘要随之更新 [C13]。卡片、级别、数字和结论没有改，逐行对照存在 `out2\records\changes_regate.txt` [N02]。
- **卡片里的“行 N”是哪种数法。**按换行符计行，与门相同，也就是 `sed`、`grep` 显示的行号 [C47]。有六张卡片的存档含单独的回车符，把它也算作换行的程序会多数出几行 [C46][C47]：`w0115`（S-B06）、`w0490`（S-B07）、`w1757`（S-B09）、`w2424`（S-B11）、`w1250`（S-B14）、`w2397`（S-C01）。这六张里落在回车符之后的 16 段行号，我逐段看过两种数法下的首尾内容，都与按换行符计行的一致 [C47]。读到正文的 276 篇里，含单独回车符的共 46 篇，名单在 `out2\records\cr_archives.txt` [C48]。
- **首次报告的行号。**首次报告没有按行号绑定的声明，用的也不是这次出错的脚本 [C08]。它自己处理行号的 `locate.py` 和 `fzfind.py` 只按换行符计行 [C51][C52]。读者写进卡片的行号，这次没有逐张复查 [N02]。
- **验证页认漏了几处。**OpenReview、Springer（9 页）、SPIE（3 页）和 preprints.org（1 页）返回的是验证页，但状态码是 200，取文脚本起初当成了正常页面 [C03]。其中 OpenReview 的同一篇论文，随后又请求了它的 PDF 网址和接口网址各一次，都被拒绝 [C03]。同一个网址没有请求过第二次 [C17][C18]。发现后把这些地址补进拒绝清单，并停用了这几个站点 [C03]。
- **77 篇没有逐篇请求出版社页面。**IEEE、AIAA、SSRN 和 ACM 连续三次拒绝之后，同一家的其余论文没有再试，直接改找公开副本 [C04]。
- **增加的渠道。**计划之外还用了 Zenodo、网页检索、按相关度排序的 arXiv 检索，以及 Europe PMC、HAL 等公开接口找副本 [C03]。需要登录的文献连接器没有使用 [N02]。
- **带 claims 的两份文件。**检索日志是 JSON，格式与原日志相同，末尾不能加 claims；带 claims 并过门的是本报告和验收计划 [C02]。
- **比较目的用转述。**没有抄录原句，原句可以在存档的同一行查到 [C04]。
- **一份任务书里的条数写错。**词表之外按题名复看的那份，写的是 1585 条，文件里是 1578 行；发出去的原文另存 [N03]。
- 检查纪律点名的扫描脚本 `reviewer_tools\scan_session.py` 不在访问范围内，没有打开；破坏性命令用自己的脚本扫描 [C13][C19]。

## 九　验收检查与前提

**第 0 步。**补充件的 SHA-256 与您给出的一致，旁边的回执结尾是 `RESULT: PASS`；它列出的 11 条依据全部对得上，没有发现与它相反的文件或状态 [C01]。答复一的 SHA-256 也与您给出的一致；它旁边有三份回执，对应这份字节的是第三份，结尾是 `RESULT: PASS`，前两份是草稿被拒的记录 [C45][C53]。

**验收计划。**计划的摘要在第一次运行检查之前记下 [C02]。检查结果 [C17][C18]：

- 运行 `r2_v1` [C17]：
  - `p1 real files: exit 0 (0 wanted) RESULT p1: PASS` [C17]
  - `p1 wrong copy (log copy: record n=1141 hits null -> 5): exit 1 (1 wanted) RESULT p1: FAIL number of never-answered scope-1 searches……` [C17]
  - `p2 real files: exit 0 (0 wanted) RESULT p2: PASS` [C17]
  - `p2 wrong copy (search record copy: Q01 openalex (status 429) hits null -> 0): exit 1 (1 wanted) RESULT p2: FAIL records whose hit count contradicts the status (violations)……` [C17]
  - `p3 real files: exit 0 (0 wanted) RESULT p3: PASS` [C17]
  - `p3 wrong copy (reading record copy: w0005 status 读过正文 -> 只读过摘要, verdict 没有做 kept): exit 1 (1 wanted) RESULT p3: FAIL reading records that break the rule (violations)` [C17]
  - `p4 real files: exit 0 (0 wanted) RESULT p4: PASS` [C17]
  - `p4 wrong copy: cannot be built, no such record` [C17]
  - `p5 real files: exit 0 (0 wanted) RESULT p5: PASS` [C17]
  - `p5 wrong copy (report copy: state in the first section (a) row 已答复 -> 没有答复): exit 1 (1 wanted) RESULT p5: FAIL section (a) rows missing or different in the new report (violations)` [C17]
  - `p6 real files: exit 0 (0 wanted) RESULT p6: PASS` [C17]
  - `p6 wrong copy (copy of the delivered report with one space added at the end): exit 1 (1 wanted) RESULT p6: FAIL delivered report SHA-256` [C17]
  - `e1 real files: exit 0 (0 wanted) RESULT e1: PASS` [C17]
  - `e1 wrong copy (request record copy: one refused url requested once more): exit 1 (1 wanted) RESULT e1: FAIL requests sent to a url after it had refused (violations)` [C17]
  - `e2 real files: exit 0 (0 wanted) RESULT e2: PASS` [C17]
  - `e2 wrong copy (briefs copy: the no-repeat rule cut from the first brief): exit 1 (1 wanted) RESULT e2: FAIL saved briefs without the no-repeat rule (violations)` [C17]
  - `e3 real files: exit 0 (0 wanted) RESULT e3: PASS` [C17]
  - `e3 wrong copy (reading record copy: one number that is not in the text added to w0043): exit 1 (1 wanted) RESULT e3: FAIL decimals in the cards that are not in the saved text (violations)` [C17]
  - `NOT AS WANTED` [C17]
- 运行 `r3_v2_p4` [C18]：
  - `p4 real files: exit 0 (0 wanted) RESULT p4: PASS` [C18]
  - `p4 wrong copy (reading record copy: w2376 status 读过正文 -> 只读过摘要, verdict 做了 kept): exit 1 (1 wanted) RESULT p4: FAIL Forecast-PEFT follows the reading rule (violations)` [C18]
  - `ALL AS WANTED` [C18]

第一次运行里，第 4 条的“应当不通过”那一份副本造不出来：脚本要从 RetroMotion 和 Forecast-PEFT 里找一篇判“没有做”的来改，而这两篇都判了“做了” [C15][C17]。检查本身没有改，只换了造副本的办法，另存为 `run_checks_v2.py`，先写理由再跑，只重跑了这一条 [C14][C16][C18]。

SUPERSEDED-OK run_checks.py 第一次运行用的就是这一份，新的一份只重跑了第 4 条，两份都要绑定 [C15][C16]

SUPERSEDED-OK renumber.txt 旁边的 renumber_wrong_copy.txt 是故意多减一个回车符的副本的输出，用来证明检查会不通过，不是新版 [C46]

**前提文件。**下面任何一份如果不同，右边的结论就要改：

| 文件 | 支撑的结论 |
|---|---|
| 补充件一 | 要补跑哪些、怎样算答复、交付什么 [C01] |
| `CRITERIA_v1.md` | 全部级别 [C07] |
| 首次报告与首次检索日志 | 32 条的选取，第二部分的四条 [C08][C09] |
| `records\searchlog_rerun_all.jsonl` | 第三部分的状态与命中数 [C06] |
| `records\screen.json` | 哪些打开、哪些没有打开 [C05] |
| `records\readings.json` | 第一、四、五、六部分 [C04] |
| `records\second_raw.json` | 复核的数字与裁定 [C11] |

应有而没有的：无 [N02]。

**破坏性命令。**用脚本扫过主会话和 30 个子代理的全部命令 [C13]。没有连接服务器，没有安装，没有移动文件，没有停止进程 [C13]。删除有一处：主会话在 23:44:18 删掉自己刚生成、还没有发出去的阅读任务书 `out2\records\briefs\read_*.md`，随即重新生成 [C13]。扫描里另一处 `rm` 是首次交付收尾时删自己的两份草稿，被会话记录重放到了补充件到达的时刻 [C13]。

## 附录 A　这次新读到正文的 276 篇

结论栏：做了，后面是卡片编号；没有做，指没有把两侧放在一起比；不在分母，指综述、数据集，或没有这两侧的任何一侧 [C04]。

| 论文 | 标识 | 由哪几条带回 | 结论 |
|---|---|---|---|
| Plans Are Not Executions: Adapting Frozen World-Model Planners to Controller-Induced Execution Shift（Danqi Zhao，2026） | <https://arxiv.org/abs/2610.22041> | Q32 | 做了，S-A01 [C04] |
| DeFeeNet: Consecutive 3D Human Motion Prediction with Deviation Feedback（Xiaoning Sun，2023） | <https://openaccess.thecvf.com/content/CVPR2023/papers/Sun_DeFeeNet_Consecutive_3D_Human_Motion_Prediction_With_Deviation_Feedback_CVPR_2023_paper.pdf> | Q25 | 做了，S-B01 [C04] |
| Forecast-PEFT: Parameter-Efficient Fine-Tuning for Pre-trained Motion Forecasting Models（Jifeng Wang，2026） | <https://arxiv.org/abs/2407.19564> | Q24 | 做了，S-B02 [C04] |
| Where are you heading? Dynamic Trajectory Prediction with Expert Goal Examples（He Zhao，2021） | <https://vision.eecs.yorku.ca/publications/ZhaoWildesICCV21.pdf> | Q30 | 做了，S-B03 [C04] |
| RetroMotion: Retrocausal Motion Forecasting Models are Instructable（Royden Wagner，2025） | <https://arxiv.org/abs/2505.20414> | 补充件点名 | 做了，S-B04 [C04] |
| Pedestrian Trajectory Prediction Using Dynamics-based Deep Learning（Honghui Wang，2024） | <https://arxiv.org/abs/2309.09021> | Q11、Q12 | 做了，S-B05 [C04] |
| RAPID: Route-Conditioned Diffusion for Controllable Motion Generation（Wenxing Lan，2026） | <https://arxiv.org/abs/2612.12293> | Q07 | 做了，S-B06 [C04] |
| SD-RouteFusion: Ego-Trajectory Prediction with SD-Map Route Conditioning（Sviatoslav Voloshyn，2026） | <https://arxiv.org/abs/2607.01139> | Q18 | 做了，S-B07 [C04] |
| Incorporating Navigation Context into Inland Vessel Trajectory Prediction: A Gaussian Mixture Model and Transformer Approach（Kathrin Donandt，2024） | <https://arxiv.org/abs/2406.02344> | Q18、Q31 | 做了，S-B08 [C04] |
| Improved context-sensitive transformer model for inland vessel trajectory prediction（Kathrin Donandt，2023） | <https://arxiv.org/abs/2406.02771> | Q31 | 做了，S-B09 [C04] |
| Generative Aircraft Trajectory Prediction with Flow Matching Conditioned on Air Traffic Control Transcription（Alex Zongo，2026） | <https://arxiv.org/abs/2612.19422> | Q08、Q13、Q15、Q17、Q22、Q25、Q26、Q30、Q31 | 做了，S-B10 [C04] |
| Target-Guided Trajectory Generation for Controllable Traffic Scenarios（Jacob Bredin，2025） | <https://odr.chalmers.se/bitstreams/de030344-533c-45a1-bc3f-81d2629eada9/download> | Q15 | 做了，S-B11 [C04] |
| GLANCE-LT: Human Planning-Aware Modelling for Long-Term Pedestrian Crossing Prediction（Leonardo Vinkestijn，2026） | <https://arxiv.org/abs/2611.37512> | Q11、Q12 | 做了，S-B12 [C04] |
| Structured Machine Theory of Mind from Agent Trajectories（Nigel F. Doering，2026） | <https://arxiv.org/abs/2611.07208> | Q08 | 做了，S-B13 [C04] |
| Spatially Conditioned Trajectory Diffusion（Yefim Nudelman，2026） | <https://arxiv.org/abs/2611.26127> | Q13、Q14、Q15、Q22、Q23、Q26 | 做了，S-B14 [C04] |
| R2-Diff: Denoising by diffusion as a refinement of retrieved motion for image-based motion prediction（Takeru Oba，2023） | <https://arxiv.org/abs/2306.09483> | Q20 | 做了，S-B15 [C04] |
| JEPA Guided Diffusion: Predictive Vision-Language Conditioning for Generative Traffic Forecasting（Trinh Tra Giang Nguyen，2026） | <https://arxiv.org/abs/2609.21379> | Q15 | 做了，S-B16 [C04] |
| ExMR: Extremity Motion Refinement for Monocular Human Motion Capture（Tom Wehrbein，2026） | <https://arxiv.org/abs/2610.26213> | Q20 | 做了，S-B17 [C04] |
| INTERACT: Interactive Planning for Autonomous Driving via Anchor-Conditioned Prediction and Trust-Region Refinement（Aron Distelzweig，2026） | <https://arxiv.org/abs/2609.31137> | Q13 | 做了，S-C01 [C04] |
| Learned versus Kinematic Trajectory Prediction under Reduced Observation Frequency（Nukhbala Gadzhiev，2026） | <https://arxiv.org/abs/2611.23198> | Q13、Q17、Q22、Q25、Q30 | 做了，S-C02 [C04] |
| Evaluating Pedestrian Trajectory Prediction Methods with Respect to Autonomous Driving（Nico Uhlemann，2024） | <https://arxiv.org/abs/2308.05194> | Q02 | 做了，S-C03 [C04] |
| Trajectory Prediction with Observations of Variable-Length for Motion Planning in Highway Merging Scenarios（Sajjad Mozaffari，2023） | <https://arxiv.org/abs/2306.05478> | Q23 | 做了，S-C04 [C04] |
| Forecasting Pedestrian Trajectory with Machine-Annotated Training Data（Olly Styles，2019） | <https://arxiv.org/abs/1905.03681> | Q27 | 做了，S-C05 [C04] |
| Short-term Inland Vessel Trajectory Prediction with Encoder-Decoder Models（Kathrin Donandt，2022） | <https://arxiv.org/abs/2406.02770> | Q31 | 做了，S-C06 [C04] |
| DriveTTO: Understanding Search and Selection in Test-Time Trajectory Optimization for End-to-End Driving（Xinyao Rao，2026） | <https://arxiv.org/abs/2611.29205> | Q13 | 做了，S-C07 [C04] |
| SceneSelect: Selective Learning for Trajectory Scene Classification and Expert Scheduling（Xinrun Wang，2026） | <https://arxiv.org/abs/2604.24514> | Q01 | 没有做 [C04] |
| A Diffusion-Model of Joint Interactive Navigation（Matthew Niedoba，2023） | <https://arxiv.org/abs/2309.12508> | Q02 | 没有做 [C04] |
| ADM: Accelerated Diffusion Model via Estimated Priors for Robust Motion Prediction under Uncertainties（Jiahui Li，2024） | <https://arxiv.org/abs/2405.00797> | Q02 | 没有做 [C04] |
| Asynchronous Large Language Model Enhanced Planner for Autonomous Driving（Yuan Chen，2024） | <https://arxiv.org/abs/2406.14556> | Q02 | 没有做 [C04] |
| Conformal Trajectory Prediction with Multi-View Data Integration in Cooperative Driving（Xi Chen，2024） | <https://arxiv.org/abs/2408.00374> | Q02 | 没有做 [C04] |
| DICE: Diverse Diffusion Model with Scoring for Trajectory Prediction（Younwoo Choi，2023） | <https://arxiv.org/abs/2310.14570> | Q02 | 没有做 [C04] |
| DyTTP: Trajectory Prediction with Normalization-Free Transformers（JianLin Zhu，2025） | <https://arxiv.org/abs/2504.05356> | Q02 | 没有做 [C04] |
| Dynamic-Group-Aware Networks for Multi-Agent Trajectory Prediction with Relational Reasoning（Chenxin Xu，2022） | <https://arxiv.org/abs/2206.13114> | Q02 | 没有做 [C04] |
| EdgeVTP: Exploration of Latency-efficient Trajectory Prediction for Edge-based Embedded Vision Applications（Seungjin Kim，2026） | <https://arxiv.org/abs/2604.16783> | Q02、Q04 | 没有做 [C04] |
| Future-Interactions-Aware Trajectory Prediction via Braid Theory（Caio Azevedo，2026） | <https://arxiv.org/abs/2603.22035> | Q02 | 没有做 [C04] |
| GDTS: Goal-Guided Diffusion Model with Tree Sampling for Multi-Modal Pedestrian Trajectory Prediction（Ge Sun，2023） | <https://arxiv.org/abs/2311.14922> | Q02 | 没有做 [C04] |
| INTENT: Trajectory Prediction Framework with Intention-Guided Contrastive Clustering（Yihong Tang，2025） | <https://arxiv.org/abs/2503.04952> | Q02 | 没有做 [C04] |
| Improving Consistency in Vehicle Trajectory Prediction Through Preference Optimization（Caio Azevedo，2025） | <https://arxiv.org/abs/2507.02406> | Q02 | 没有做 [C04] |
| Improving Out-of-Distribution Generalization of Trajectory Prediction for Autonomous Driving via Polynomial Representations（Yue Yao，2024） | <https://arxiv.org/abs/2407.13431> | Q02 | 没有做 [C04] |
| Inferring Relational Potentials in Interacting Systems（Armand Comas Massagué，2023） | <https://arxiv.org/abs/2310.14466> | Q02 | 没有做 [C04] |
| JPPD: Joint Prediction–Planning Diffusion with Differentiable Safety Guidance for Dynamic Obstacle Avoidance in Intelligent Transportation Systems（Jiahao Wu，2026） | <https://arxiv.org/abs/2606.20686> | Q02、Q04、Q07 | 没有做 [C04] |
| Likelihood-Based Diverse Sampling for Trajectory Forecasting（Yecheng Jason Ma，2020） | <https://arxiv.org/abs/2011.15084> | Q02 | 没有做 [C04] |
| MCENET: Multi-Context Encoder Network for Homogeneous Agent Trajectory Prediction in Mixed Traffic（Hao Cheng，2020） | <https://arxiv.org/abs/2002.05966> | Q02 | 没有做 [C04] |
| OCTR2A: Real-Time RGB-to-BEV Trajectory Projection and Forecasting at Urban Intersections（Emanuele Iacobelli，2026） | <https://arxiv.org/abs/2611.24352> | Q02 | 没有做 [C04] |
| Predicting Long-Term Human Behaviors in Discrete Representations via Physics-Guided Diffusion（Zhitian Zhang，2024） | <https://arxiv.org/abs/2405.19528> | Q02 | 没有做 [C04] |
| ReflexDiffusion: Reflection-Enhanced Trajectory Planning for High-lateral-acceleration Scenarios in Autonomous Driving（Xuemei Yao，2026） | <https://arxiv.org/abs/2601.09377> | Q02 | 没有做 [C04] |
| Rethinking Training & Inference for Forecasting: Linking Winner-Take-All back to GMMs（Qiyuan Wu，2026） | <https://arxiv.org/abs/2606.26424> | Q02 | 没有做 [C04] |
| RoboDriveVLM: A Novel Benchmark and Baseline towards Robust Vision-Language Models for Autonomous Driving（Dacheng Liao，2025） | <https://arxiv.org/abs/2512.01300> | Q02 | 没有做 [C04] |
| Scaling Laws of Motion Forecasting and Planning Technical Report（Mustafa Baniodeh，2025） | <https://arxiv.org/abs/2506.08228> | Q02 | 没有做 [C04] |
| TNT: Target-driveN Trajectory Prediction（Hang Zhao，2020） | <https://arxiv.org/abs/2008.08294> | Q02、Q13 | 没有做 [C04] |
| TacticGen: Grounding Adaptable and Scalable Generation of Football Tactics（Sheng Xu，2026） | <https://arxiv.org/abs/2604.18210> | Q02 | 没有做 [C04] |
| Uncertainty-Aware Diffusion Model for Multimodal Highway Trajectory Prediction via DDIM Sampling（Marion Neumeier，2026） | <https://arxiv.org/abs/2602.21319> | Q02 | 没有做 [C04] |
| eCP: Equivariant Conformal Prediction with pre-trained models（Nikolaos Bousias，2026） | <https://arxiv.org/abs/2602.03986> | Q02 | 没有做 [C04] |
| 基于多模态深度融合网络的无人机轨迹预测 (Efficient UAV Trajectory prediction: A multi-modal deep diffusion framework)（Yuan Gao，2026） | <https://arxiv.org/abs/2602.00107> | Q02 | 没有做 [C04] |
| A Cooperation Control Framework Based on Admittance Control and Time-varying Passive Velocity Field Control for Human-Robot Co-carrying Tasks（Van Trong Dang，2025） | <https://arxiv.org/abs/2407.21339> | Q03 | 没有做 [C04] |
| Adaptable Human Intention and Trajectory Prediction for Human-Robot Collaboration（Abulikemu Abuduweili，2019） | <https://arxiv.org/abs/1909.05089> | Q03 | 没有做 [C04] |
| AdvDO: Realistic Adversarial Attacks for Trajectory Prediction（Yulong Cao，2022） | <https://arxiv.org/abs/2209.08744> | Q03 | 没有做 [C04] |
| An End-to-End Framework of Road User Detection, Tracking, and Prediction from Monocular Images（Hao Cheng，2023） | <https://arxiv.org/abs/2308.05026> | Q03 | 没有做 [C04] |
| Bidirectional Progressive Transformer for Interaction Intention Anticipation（Zichen Zhang，2024） | <https://arxiv.org/abs/2405.05552> | Q03 | 没有做 [C04] |
| EPN: An Ego Vehicle Planning-Informed Network for Target Trajectory Prediction（Saiqian Peng，2024） | <https://arxiv.org/abs/2412.14442> | Q03 | 没有做 [C04] |
| Physics-Informed Koopman Learning for Data-Efficient System Identification of Automated Vehicle Dynamics（Hangyu Li，2026） | <https://arxiv.org/abs/2610.24588> | Q03 | 没有做 [C04] |
| Prediction-Error-Tightened MPC for Socially Compliant Crowd Navigation（Alessandro Febbraro，2026） | <https://arxiv.org/abs/2611.15781> | Q03 | 没有做 [C04] |
| Risk-Aware Off-Road Obstacle Avoidance With Coherent Gaussian-Process Sampling（Nobuaki Aoki，2026） | <https://arxiv.org/abs/2612.02311> | Q03 | 没有做 [C04] |
| Action Emergence from Streaming Intent（Pengfei Jing，2026） | <https://arxiv.org/abs/2605.12622> | Q07 | 没有做 [C04] |
| Diffusion Forcing Planner: History-Annealed Planning with Time-Dependent Guidance for Autonomous Driving（Zehan Zhang，2026） | <https://arxiv.org/abs/2606.11019> | Q07 | 没有做 [C04] |
| Discrete Diffusion for Reflective Vision-Language-Action Models in Autonomous Driving（Pengxiang Li，2025） | <https://arxiv.org/abs/2509.20109> | Q07 | 没有做 [C04] |
| DriveAnchor: Progressive Anchor-based Flow Learning for Autonomous Driving Planning（Limin Yan，2026） | <https://arxiv.org/abs/2606.00519> | Q07 | 没有做 [C04] |
| End-to-end Conditional Diffusion for Realistic and Controllable Visual Traffic Scenario Generation（Jingzheng Li，2026） | <https://arxiv.org/abs/2607.18637> | Q07 | 没有做 [C04] |
| FlowDrive: Energy Flow Field for End-to-End Autonomous Driving（Hao Jiang，2025） | <https://arxiv.org/abs/2509.14303> | Q07 | 没有做 [C04] |
| ForeDrive: Foresight-Guided End-to-End Autonomous Driving with a Planning-Relevant Latent World Model（Sinuo Wang，2026） | <https://arxiv.org/abs/2609.26299> | Q07 | 没有做 [C04] |
| From Likelihood to Utility: Quality-Axis Diffusion for End-to-End Autonomous Driving（Junjie Yang，2026） | <https://arxiv.org/abs/2610.23885> | Q07 | 没有做 [C04] |
| Guided Conditional Diffusion for Controllable Traffic Simulation（Ziyuan Zhong，2022） | <https://arxiv.org/abs/2210.17366> | Q07、Q15 | 没有做 [C04] |
| Interaction-Aware Diffusion for Safety-Critical Scenario Generation via Latent World Models（Huiwen Yang，2026） | <https://arxiv.org/abs/2612.36025> | Q07 | 没有做 [C04] |
| Is Energy Guidance All You Need? Training-Free Norm Injection for Driving World Models（Xiyan Su，2026） | <https://arxiv.org/abs/2607.10781> | Q07 | 没有做 [C04] |
| When World Models Dream Wrong: Physical-Conditioned Adversarial Attacks against World Models（Zhixiang Guo，2026） | <https://arxiv.org/abs/2602.18739> | Q07 | 没有做 [C04] |
| Conditioning Aircraft Trajectory Prediction on Meteorological Data with a Physics-Informed Machine Learning Approach（Amy Hodgkin，2026） | <https://arxiv.org/abs/2601.03152> | Q08 | 没有做 [C04] |
| Flight Trajectory Prediction Based on Automatic Dependent Surveillance-Broadcast Data Fusion with Interacting Multiple Model and Informer Framework（Fan Li，2025） | <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12031469/> | Q08 | 没有做 [C04] |
| Hybrid clustering/HMM constrained-based learning for Aircraft Trajectory Prediction（Harris Georgiou，2018） | <https://doi.org/10.5281/zenodo.1174083> | Q08 | 没有做 [C04] |
| Pivot-Centric Trajectory Prediction: Bridging Long Horizons via Dynamical Guidance（Xiucong Zhao，2026） | <https://arxiv.org/abs/2608.03521> | Q08、Q11、Q12、Q13、Q14、Q15、Q17、Q22、Q23、Q25、Q26、Q27、Q30、Q31 | 没有做 [C04] |
| Predicting Aircraft Trajectories: A Deep Generative Convolutional Recurrent Neural Networks Approach（Yulin Liu，年份未列出） | <https://arxiv.org/abs/1812.11670> | Q08 | 没有做 [C04] |
| Semi-supervised Semantics-guided Adversarial Training for Robust Trajectory Prediction（Ruochen Jiao，2022） | <https://arxiv.org/abs/2205.14230> | Q08、Q11、Q12、Q13、Q14、Q15、Q17、Q22、Q23、Q25、Q26、Q30、Q31 | 没有做 [C04] |
| Trajectory Prediction Sensitivity Analysis Using Monte Carlo Simulations（Julia Rudnyk，2018） | <https://repository.tudelft.nl/file/File_fe69c09c-5d29-41d3-85f9-c3ba40c71d21> | Q08 | 没有做 [C04] |
| Active Interaction-Aware Model Predictive Path Integral via Ego-Conditioned Generative Predictions（Khaled A. Mustafa，2026） | <https://arxiv.org/abs/2608.21400> | Q10 | 没有做 [C04] |
| GeoAuto: Output-Level Geometry Supervision for Driving VLAs（Feng Qiao，2026） | <https://arxiv.org/abs/2612.15210> | Q10 | 没有做 [C04] |
| HYPE: Hybrid Planning with Ego Proposal-Conditioned Predictions（Hang Yu，2025） | <https://arxiv.org/abs/2510.12733> | Q10 | 没有做 [C04] |
| Multiple Object Forecasting: Predicting Future Object Locations in Diverse Environments（Olly Styles，2020） | <https://arxiv.org/abs/1909.11944> | Q10 | 没有做 [C04] |
| V2X-RECT: An Efficient V2X Trajectory Prediction Framework via Redundant Interaction Filtering and Tracking Error Correction（Xiangyan Kong，2025） | <https://arxiv.org/abs/2511.17941> | Q10 | 没有做 [C04] |
| 3D Pedestrian Trajectory Prediction using Deep Learning from Kinect Data（Jafari，2025） | <https://doi.org/10.61882/jgit.13.1.1> | Q11、Q12 | 没有做 [C04] |
| An End-to-End Learning Approach for Trajectory Prediction in Pedestrian Zones（Ha Q. Ngo，2020） | <https://arxiv.org/abs/2004.04787> | Q11、Q12 | 没有做 [C04] |
| Context-aware Multi-task Learning for Pedestrian Intent and Trajectory Prediction（Farzeen Munir，2024） | <https://arxiv.org/abs/2407.17162> | Q11 | 没有做 [C04] |
| DreamDrive: Proactive Multi-Future Prediction for Safe Autonomous Navigation in Chaotic Mixed Traffic（Adishree Gupta，2026） | <https://doi.org/10.5281/zenodo.22021079> | Q11、Q12、Q13、Q15、Q22 | 没有做 [C04] |
| Enhancing Deep Neural Network-based Trajectory Prediction: Fine-tuning and Inherent Movement-driven Post-processing（Daeho Kim，年份未列出） | <https://par.nsf.gov/servlets/purl/10201431> | Q11 | 没有做 [C04] |
| Enhancing Maritime Safety: Estimating Collision Probabilities with Trajectory Prediction Boundaries Using Deep Learning Models（Robertas Jurkus，2025） | <https://doi.org/10.3390/s25051365> | Q11 | 没有做 [C04] |
| FRA-LSTM: A Vessel Trajectory Prediction Method Based on Fusion of the Forward and Reverse Sub-Network（Jin Chen，2022） | <https://arxiv.org/abs/2201.07606> | Q11、Q13、Q15、Q17、Q18、Q22、Q23、Q25、Q26、Q30、Q31 | 没有做 [C04] |
| Graph-based Spatial Transformer with Memory Replay for Multi-future Pedestrian Trajectory Prediction（Lihuan Li，2022） | <https://arxiv.org/abs/2206.05712> | Q11、Q12、Q13、Q17、Q22、Q25、Q27、Q30、Q31 | 没有做 [C04] |
| Learning the Pedestrian-Vehicle Interaction for Pedestrian Trajectory Prediction（Chi Zhang，2022） | <https://arxiv.org/abs/2202.05334> | Q11、Q12、Q27 | 没有做 [C04] |
| Pedestrian trajectory prediction based on improved avoidance force algorithm（Jiazhe Miao，2024） | <https://doi.org/10.21203/rs.3.rs-3922637/v1> | Q11、Q12 | 没有做 [C04] |
| Polar Collision Grids: Effective Interaction Modelling for Pedestrian Trajectory Prediction in Shared Space Using Collision Checks（Mahsa Golchoubian，2023） | <https://arxiv.org/abs/2308.06654> | Q11、Q12、Q13、Q27 | 没有做 [C04] |
| Sparse Pedestrian Character Learning for Trajectory Prediction（Yonghao Dong，2023） | <https://arxiv.org/abs/2311.15512> | Q11 | 没有做 [C04] |
| Trajectory Prediction for Collision Avoidance of Vulnerable Road Users in CCAM Scenarios Using Stacking Regression and Deep Learning（Raúl Parada，2026） | <https://doi.org/10.5772/intechopen.1013456> | Q11、Q12 | 没有做 [C04] |
| DenseCAvoid: Real-time Navigation in Dense Crowds using Anticipatory Behaviors（Adarsh Jagan Sathyamoorthy，2020） | <https://arxiv.org/abs/2002.03038> | Q12 | 没有做 [C04] |
| Development of pedestrian collision avoidance strategy based on the fusion of Markov and social force models（Bin Tang，2024） | <https://doi.org/10.5194/ms-15-17-2024> | Q12 | 没有做 [C04] |
| ForceFormer: Exploring Social Force and Transformer for Pedestrian Trajectory Prediction（Weicheng Zhang，2023） | <https://arxiv.org/abs/2302.07583> | Q12、Q27 | 没有做 [C04] |
| PeRoI: A Pedestrian-Robot Interaction Dataset for Learning Avoidance, Neutrality, and Attraction Behaviors in Social Navigation（Subham Agrawal，2025） | <https://arxiv.org/abs/2503.16481> | Q12 | 没有做 [C04] |
| Pedestrian Trajectory Prediction Based on Social Interactions Learning with Random Weights（Jiajia Xie，2024） | <https://arxiv.org/abs/2501.07711> | Q12 | 没有做 [C04] |
| SFMGNet: A Physics-based Neural Network To Predict Pedestrian Trajectories（Sakif Hossain，2022） | <https://arxiv.org/abs/2202.02791> | Q12 | 没有做 [C04] |
| Conformal Prediction in The Loop: A Feedback-Based Uncertainty Model for Trajectory Optimization（Han Wang，2025） | <https://arxiv.org/abs/2510.16376> | Q13 | 没有做 [C04] |
| DriveIntent（Sajith. J，2026） | <https://doi.org/10.5281/zenodo.20117111> | Q13、Q27 | 没有做 [C04] |
| Hilbert Space Embedding-based Trajectory Optimization for Multi-Modal Uncertain Obstacle Trajectory Prediction（Basant Sharma，2023） | <https://arxiv.org/abs/2310.08270> | Q13 | 没有做 [C04] |
| Incorporating Target Vehicle Trajectories Predicted by Deep Learning Into Model Predictive Controlled Vehicles（Ni Dang，2023） | <https://arxiv.org/abs/2310.02843> | Q13 | 没有做 [C04] |
| MGTraj: Multi-Granularity Goal-Guided Human Trajectory Prediction with Recursive Refinement Network（Ge Sun，2025） | <https://arxiv.org/abs/2509.09200> | Q13、Q22 | 没有做 [C04] |
| Multi-vessel Interaction-Aware Trajectory Prediction and Collision Risk Assessment（Md Mahbub Alam，2025） | <https://arxiv.org/abs/2509.01836> | Q13、Q31 | 没有做 [C04] |
| Neural Trajectory Model: Implicit Neural Trajectory Representation for Trajectories Generation（Zihan Yu，2024） | <https://arxiv.org/abs/2402.01254> | Q13 | 没有做 [C04] |
| PiP: Planning-informed Trajectory Prediction for Autonomous Driving（Haoran Song，2021） | <https://arxiv.org/abs/2003.11476> | Q13、Q17、Q22、Q25 | 没有做 [C04] |
| Post-interactive Multimodal Trajectory Prediction for Autonomous Driving（Ziyi Huang，2025） | <https://arxiv.org/abs/2503.09366> | Q13 | 没有做 [C04] |
| Probabilistic Trajectory Prediction with Structural Constraints（Weiming Zhi，2021） | <https://arxiv.org/abs/2107.04193> | Q13 | 没有做 [C04] |
| ScePT: Scene-consistent, Policy-based Trajectory Predictions for Planning（Yuxiao Chen，2022） | <https://arxiv.org/abs/2206.13387> | Q13 | 没有做 [C04] |
| DenseKoopman: A Plug-and-Play Framework for Dense Pedestrian Trajectory Prediction（Xianbang Li，2024） | <https://doi.org/10.24963/ijcai.2024/113> | Q14 | 没有做 [C04] |
| Online Aggregation of Trajectory Predictors（Alex Tong，2025） | <https://arxiv.org/abs/2502.07178> | Q14、Q23、Q26 | 没有做 [C04] |
| PnP-Corrector: A Universal Correction Framework for Coupled Spatiotemporal Forecasting（Hao Wu，2026） | <https://arxiv.org/abs/2605.08935> | Q14 | 没有做 [C04] |
| Language-Guided Traffic Simulation via Scene-Level Diffusion（Ziyuan Zhong，2023） | <https://arxiv.org/abs/2306.06344> | Q15 | 没有做 [C04] |
| Optimizing Diffusion Models for Joint Trajectory Prediction and Controllable Generation（Yixiao Wang，2024） | <https://arxiv.org/abs/2408.00766> | Q15 | 没有做 [C04] |
| Safe-Sim: Safety-Critical Closed-Loop Traffic Simulation with Diffusion-Controllable Adversaries（Wei-Jer Chang，2024） | <https://arxiv.org/abs/2401.00391> | Q15 | 没有做 [C04] |
| Safety-Critical Traffic Simulation with Guided Latent Diffusion Model（Mingxing Peng，2025） | <https://arxiv.org/abs/2505.00515> | Q15 | 没有做 [C04] |
| Trajectory-Level Mode Guidance for Controllable Diffusion-Based Multi-Robot Motion Planning（Tianyou Yu，2026） | <https://arxiv.org/abs/2609.36530> | Q15 | 没有做 [C04] |
| Versatile Behavior Diffusion for Generalized Traffic Agent Simulation（Zhiyu Huang，2024） | <https://arxiv.org/abs/2404.02524> | Q15 | 没有做 [C04] |
| Virtual Target Trajectory Prediction for Stochastic Targets（Marc Schneider，2025） | <https://arxiv.org/abs/2504.01851> | Q15 | 没有做 [C04] |
| A Novel Benchmarking Paradigm and a Scale- and Motion-Aware Model for Egocentric Pedestrian Trajectory Prediction（Amir Rasouli，2024） | <https://arxiv.org/abs/2310.10424> | Q17 | 没有做 [C04] |
| DRL-Based Trajectory Tracking for Motion-Related Modules in Autonomous Driving（Yinda Xu，2023） | <https://arxiv.org/abs/2308.15991> | Q17、Q23、Q26 | 没有做 [C04] |
| Data assimilation and agent-based modelling: towards the incorporation of categorical agent parameters（Patricia Ternes，2022） | <https://doi.org/10.12688/openreseurope.14144.2> | Q17 | 没有做 [C04] |
| Interpretable Goal-Based model for Vehicle Trajectory Prediction in Interactive Scenarios（Amina Ghoul，2023） | <https://arxiv.org/abs/2308.04312> | Q17 | 没有做 [C04] |
| Intra-Agent Motion and Inter-Agent Relation Learning for Map-Free Trajectory Prediction（Wenyi Xiong，2025） | <https://arxiv.org/abs/2512.02368> | Q17 | 没有做 [C04] |
| LTMSformer: A Local Trend-Aware Attention and Motion State Encoding Transformer for Multi-Agent Trajectory Prediction（Yixin Yan，2025） | <https://arxiv.org/abs/2507.04634> | Q17 | 没有做 [C04] |
| MTGNet: Multi-Agent End-to-End Motion Trajectory Prediction with Multimodal Panoramic Dynamic Graph（Yinfei Dai，2025） | <https://doi.org/10.3390/app15105244> | Q17 | 没有做 [C04] |
| MTP-GO: Graph-Based Probabilistic Multi-Agent Trajectory Prediction with Neural ODEs（Theodor Westny，2023） | <https://arxiv.org/abs/2302.00735> | Q17 | 没有做 [C04] |
| MTR++: Multi-Agent Motion Prediction with Symmetric Scene Modeling and Guided Intention Querying（Shaoshuai Shi，2023） | <https://arxiv.org/abs/2306.17770> | Q17 | 没有做 [C04] |
| MTR-A: 1st Place Solution for 2022 Waymo Open Dataset Challenge - Motion Prediction（Shaoshuai Shi，2022） | <https://arxiv.org/abs/2209.10033> | Q17 | 没有做 [C04] |
| Motion Trajectory Prediction in Dynamic Human-Robot Shared Workspaces（Samuele Dell'Oca，2025） | <https://doi.org/10.5281/zenodo.15720093> | Q17 | 没有做 [C04] |
| Pedestrian Motion Characteristic-based Trajectory Prediction from the Driver's Perspective（Mengtao Huang，2023） | <https://doi.org/10.21203/rs.3.rs-3209456/v1> | Q17 | 没有做 [C04] |
| Pioneering SE(2)-Equivariant Trajectory Planning for Automated Driving（Steffen Hagedorn，2024） | <https://arxiv.org/abs/2403.11304> | Q17 | 没有做 [C04] |
| Query-Informed Multi-Agent Motion Prediction（Chong Guo，2023） | <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10780439/> | Q17 | 没有做 [C04] |
| RobustTP: End-to-End Trajectory Prediction for Heterogeneous Road-Agents in Dense Traffic with Noisy Sensor Inputs（Rohan Chandra，2019） | <https://arxiv.org/abs/1907.08752> | Q17 | 没有做 [C04] |
| SemanticFormer: Holistic and Semantic Traffic Scene Representation for Trajectory Prediction using Knowledge Graphs（Zhigang Sun，2024） | <https://arxiv.org/abs/2404.19379> | Q17 | 没有做 [C04] |
| Spatio-Temporal Branching for Motion Prediction using Motion Increments（Jiexin Wang，2023） | <https://arxiv.org/abs/2308.01097> | Q17 | 没有做 [C04] |
| TPK: Trustworthy Trajectory Prediction Integrating Prior Knowledge For Interpretability and Kinematic Feasibility（Marius Baden，2025） | <https://arxiv.org/abs/2505.06743> | Q17 | 没有做 [C04] |
| Towards Complete Input Representations for Vehicle Trajectory Prediction Models（Marcel Milich，2024） | <https://doi.org/10.5281/zenodo.14358154> | Q17 | 没有做 [C04] |
| Context-Informed Ship Trajectory Prediction via Conditional Attention（Yuan Guan，2026） | <https://arxiv.org/abs/2607.27418> | Q18 | 没有做 [C04] |
| DEMO: A Dynamics-Enhanced Learning Model for Multi-Horizon Trajectory Prediction in Autonomous Vehicles（Chengyue Wang，2025） | <https://arxiv.org/abs/2412.20784> | Q18 | 没有做 [C04] |
| Planning-oriented Cooperative Perception among Heterogeneous Vehicles（Han Zheng，年份未列出） | <https://par.nsf.gov//servlets/purl/10635976> | Q18 | 没有做 [C04] |
| Reliable trajectory prediction in scene fusion based on spatio-temporal Structure Causal Model（Jianmin Liu，2024） | <https://doi.org/10.1016/j.inffus.2024.102309> | Q18 | 没有做 [C04] |
| The Ship Movement Trajectory Prediction Algorithm Using Navigational Data Fusion（Borkowski，2017） | <https://doi.org/10.3390/s17061432> | Q18 | 没有做 [C04] |
| Exploring Map-based Features for Efficient Attention-based Vehicle Motion Prediction（Carlos Gómez-Huélamo，2022） | <https://arxiv.org/abs/2205.13071> | Q19 | 没有做 [C04] |
| MAP: End-to-End Autonomous Driving with Map-Assisted Planning（Huilin Yin，2025） | <https://arxiv.org/abs/2509.13926> | Q19 | 没有做 [C04] |
| Motion planning for off-road autonomous driving based on human-like cognition and weight adaptation（Yuchun Wang，2024） | <https://arxiv.org/abs/2404.17820> | Q19 | 没有做 [C04] |
| OSM vs HD Maps: Map Representations for Trajectory Prediction（Jing-Yan Liao，2023） | <https://arxiv.org/abs/2311.02305> | Q19 | 没有做 [C04] |
| Vehicle Motion Forecasting using Prior Information and Semantic-assisted Occupancy Grid Maps（Rabbia Asghar，2023） | <https://arxiv.org/abs/2308.04303> | Q19 | 没有做 [C04] |
| WOMD-LiDAR: Raw Sensor Dataset Benchmark for Motion Forecasting（Kan Chen，2024） | <https://arxiv.org/abs/2304.03834> | Q19、Q20、Q21 | 没有做 [C04] |
| MASAR: Motion–Appearance Synergy Refinement for Joint Detection and Trajectory Forecasting（Mohammed Amine Bencheikh Lehocine，2026） | <https://arxiv.org/abs/2602.13003> | Q20 | 没有做 [C04] |
| Query-Centric Trajectory Prediction（Zikang Zhou，2023） | <https://openaccess.thecvf.com/content/CVPR2023/papers/Zhou_Query-Centric_Trajectory_Prediction_CVPR_2023_paper.pdf> | Q20 | 没有做 [C04] |
| ReMAP: Neural Model Reprogramming with Network Inversion and Retrieval-Augmented Mapping for Adaptive Motion Forecasting（Sharmita Dey，2024） | <https://doi.org/10.52202/079017-0794> | Q20 | 没有做 [C04] |
| Bootstrap Motion Forecasting With Self-Consistent Constraints（Maosheng Ye，2022） | <https://arxiv.org/abs/2204.05859> | Q21 | 没有做 [C04] |
| Boundary-Guided Trajectory Prediction for Road Aware and Physically Feasible Autonomous Driving（Ahmed Abouelazm，2025） | <https://arxiv.org/abs/2505.06740> | Q21 | 没有做 [C04] |
| FutureNet-LOF: Joint Trajectory Prediction and Lane Occupancy Field Prediction with Future Context Encoding（Mingkun Wang，2024） | <https://arxiv.org/abs/2406.14422> | Q21 | 没有做 [C04] |
| GANet: Goal Area Network for Motion Forecasting（Mingkun Wang，2023） | <https://arxiv.org/abs/2209.09723> | Q21 | 没有做 [C04] |
| LANet: A Lane Boundaries-Aware Approach For Robust Trajectory Prediction（Muhammad Atta ur Rahman，2025） | <https://arxiv.org/abs/2507.01308> | Q21 | 没有做 [C04] |
| US12497071B2 - Predicted moving trajectory processing method and apparatus, and constraint barrier display method and apparatus（Mengyu Lu，2025） | <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12497071> | Q21 | 没有做 [C04] |
| VisionNet: A Drivable-space-based Interactive Motion Prediction Network for Autonomous Driving（Yanliang Zhu，2020） | <https://arxiv.org/abs/2001.02354> | Q21 | 没有做 [C04] |
| Adaptive Output Steps: FlexiSteps Network for Dynamic Trajectory Prediction（Yunxiang Liu，2025） | <https://arxiv.org/abs/2508.17797> | Q22 | 没有做 [C04] |
| Anchoring Motion, Refining Trajectories: Generalizable Continuous Neural Decoding（Fanqi Shen，年份未列出） | <https://arxiv.org/abs/2611.21335> | Q22、Q31 | 没有做 [C04] |
| CARE-Drive: Component-wise Alternating Refinement of Ego-trajectories for Vision-Language-Action Driving（Xiao Ma，2026） | <https://arxiv.org/abs/2611.15360> | Q22 | 没有做 [C04] |
| DriveSuprim: Towards Precise Trajectory Selection for End-to-End Planning（Wenhao Yao，2026） | <https://arxiv.org/abs/2506.06659> | Q22 | 没有做 [C04] |
| Enhancing Trajectory Prediction using Sparse Outputs: Application to Team Sports（Brandon Victor，2021） | <https://arxiv.org/abs/2106.00173> | Q22 | 没有做 [C04] |
| Physics-Guided Residual Learning for Phase-Aware UAV Trajectory Prediction in Urban Environments（Md Ashraful Islam，2026） | <https://doi.org/10.21203/rs.3.rs-9876977/v1> | Q22、Q23 | 没有做 [C04] |
| Recursive Least Squares Based Refinement Network for Vehicle Trajectory Prediction（Shengyi Li，2022） | <https://doi.org/10.3390/electronics11121859> | Q22 | 没有做 [C04] |
| SR-LSTM: State Refinement for LSTM towards Pedestrian Trajectory Prediction（Pu Zhang，2019） | <https://arxiv.org/abs/1903.02793> | Q22 | 没有做 [C04] |
| US12365361B2 - Agent trajectory prediction using target locations（Hang Zhao，2025） | <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12365361> | Q22 | 没有做 [C04] |
| Vehicle Trajectory Prediction Using Residual Diffusion Model Based on Image Information（Wei He，2024） | <https://doi.org/10.3390/app142210350> | Q22 | 没有做 [C04] |
| SIPTraj: Map-Free End-to-End Trajectory Prediction via Physics-Guided Scene Interaction（Feifei Liu，2026） | <https://arxiv.org/abs/2608.00779> | Q23 | 没有做 [C04] |
| Towards Single Source Domain Generalisation in Trajectory Prediction: A Motion Prior Based Approach（Renhao Huang，2023） | <https://proceedings.mlr.press/v232/huang23a/huang23a.pdf> | Q23 | 没有做 [C04] |
| TrajMamba: An Ego-Motion-Guided Mamba Model for Pedestrian Trajectory Prediction from an Egocentric Perspective（Yusheng Peng，2026） | <https://arxiv.org/abs/2603.14739> | Q23 | 没有做 [C04] |
| Latency Reduction in CloudVR: Cloud Prediction, Edge Correction（Ali Majlesi Kopaee，2024） | <https://arxiv.org/abs/2410.01898> | Q25 | 没有做 [C04] |
| Mind the Noise: Sensitivity of Transformer-based Interaction-Aware Trajectory Prediction Models to Noisy Data（Shahab Salehi，2026） | <https://arxiv.org/abs/2606.21344> | Q25 | 没有做 [C04] |
| Barrier Function Conformal Safety Clearance Certification with CVaR for Driving Trajectory Selection（Pei Yu Chang，2026） | <https://arxiv.org/abs/2608.26533> | Q26 | 没有做 [C04] |
| CoRT-Predictor: Chain of Risk Thought Autoregressive Trajectory Predictor for Autonomous Driving（Yanlin Jiang，2026） | <https://doi.org/10.1109/cvprf71909.2026.00112> | Q26 | 没有做 [C04] |
| Frozen LLMs as Map-Aware Spatio-Temporal Reasoners for Vehicle Trajectory Prediction（Yanjiao Liu，2026） | <https://arxiv.org/abs/2604.21479> | Q26 | 没有做 [C04] |
| PRANK: motion Prediction based on RANKing（Yuriy Biktairov，2020） | <https://arxiv.org/abs/2010.12007> | Q26、Q30 | 没有做 [C04] |
| Rethinking Gaussian Trajectory Predictors: Calibrated Uncertainty for Safe Planning（Fatemeh Cheraghi Pouria，2026） | <https://arxiv.org/abs/2603.10407> | Q26 | 没有做 [C04] |
| SingularTrajectory: Universal Trajectory Predictor Using Diffusion Model（Inhwan Bae，2024） | <https://arxiv.org/abs/2403.18452> | Q26 | 没有做 [C04] |
| A Hybrid Diffusion World Model for UAV Trajectory Forecasting and Collision Risk Estimation in Dense 3D Environments（Bao Nguyen，2026） | <https://doi.org/10.32604/iasc.2026.088941> | Q27 | 没有做 [C04] |
| Intention Enhanced Diffusion Model for Multimodal Pedestrian Trajectory Prediction（Yu Liu，2025） | <https://arxiv.org/abs/2508.04229> | Q27 | 没有做 [C04] |
| Latency-Aware Safety Arbitration for Distributionally Robust Autonomous Driving: A Closed-Loop CARLA Evaluation（Gamal Zayed，2026） | <https://doi.org/10.5281/zenodo.24322228> | Q27 | 没有做 [C04] |
| MINet: A Pedestrian Trajectory Forecasting Method with Multi-Information Feature Fusion（Tao Yuan，2025） | <https://doi.org/10.31577/cai_2025_1_202> | Q27 | 没有做 [C04] |
| MUSCLE-NET: Predicted-Multiscale-Aware Network for Pedestrian Trajectory Forecasting（Yu Liu，2026） | <https://arxiv.org/abs/2606.00471> | Q27 | 没有做 [C04] |
| Multi-Transmotion: Pre-trained Model for Human Motion Prediction（Yang Gao，2024） | <https://arxiv.org/abs/2411.02673> | Q27 | 没有做 [C04] |
| Pedestrian trajectory prediction model for spatio-temporal graph networks combined with speed control（Zhou (Eric) Shen，2022） | <https://doi.org/10.21203/rs.3.rs-2204255/v1> | Q27 | 没有做 [C04] |
| RealTraj: Towards Real-World Pedestrian Trajectory Forecasting（Ryo Fujii，2025） | <https://arxiv.org/abs/2411.17376> | Q27 | 没有做 [C04] |
| SceneAware: Scene-Constrained Pedestrian Trajectory Prediction with LLM-Guided Walkability（Juho Bai，2025） | <https://arxiv.org/abs/2506.14144> | Q27 | 没有做 [C04] |
| SocialCVAE: Predicting Pedestrian Trajectory via Interaction Conditioned Latents（Wei Xiang，2024） | <https://arxiv.org/abs/2402.17339> | Q27 | 没有做 [C04] |
| Trajectory-Aware Pedestrian Crossing and Time-to-Crosswalk Prediction with Calibration（Yujin Roh，2026） | <https://doi.org/10.21203/rs.3.rs-11062218/v1> | Q27 | 没有做 [C04] |
| Learning Neural Traffic Rules（Xuan Zhang，2023） | <https://arxiv.org/abs/2312.01498> | Q29 | 没有做 [C04] |
| RuleFuser: Injecting Rules in Evidential Networks for Robust Out-of-Distribution Trajectory Prediction（Jay Patrikar，2024 (infe） | <https://vindulamj.github.io/rss24-avas-workshop/assets/pdf/papers/01.pdf> | Q29 | 没有做 [C04] |
| Uncertainty-Aware Trajectory Prediction via Rule-Regularized Heteroscedastic Deep Classification（Kumar Manas，2025） | <https://arxiv.org/abs/2504.13111> | Q29 | 没有做 [C04] |
| Non-Parametric Spatiotemporal Trajectory Prediction via State-Conditioned Transition Sampling（Michael Fore，2026） | <https://cdn.amazon.science/6d/7e/1fd01122444ab20e9d528df6a6f7/trajectory-prediction-short-paper.pdf> | Q30 | 没有做 [C04] |
| Online Trajectory Prediction for Metropolitan Scale Mobility Digital Twin（Zipei Fan，2022） | <https://arxiv.org/abs/2207.03575> | Q30 | 没有做 [C04] |
| A Multi-Modal Knowledge-Enhanced Framework for Vessel Trajectory Prediction（Haomin Yu，2025） | <https://arxiv.org/abs/2503.21834> | Q31 | 没有做 [C04] |
| A Ship Trajectory Prediction Framework Based on a Recurrent Neural Network（Yongfeng Suo，2020） | <https://pmc.ncbi.nlm.nih.gov/articles/PMC7570964> | Q31 | 没有做 [C04] |
| CmIVTP: Cross-modal Interaction-based Vessel Trajectory Prediction for Maritime Intelligence（Yuxu Lu，2026） | <https://arxiv.org/abs/2605.26524> | Q31 | 没有做 [C04] |
| Deep Learning Methods for Vessel Trajectory Prediction based on Recurrent Neural Networks（Samuele Capobianco，2021） | <https://arxiv.org/abs/2101.02486> | Q31 | 没有做 [C04] |
| DiffuTraj: A Stochastic Vessel Trajectory Prediction Approach via Guided Diffusion Process（Changlin Li，2024） | <https://arxiv.org/abs/2410.09550> | Q31 | 没有做 [C04] |
| Hierarchical Two-Stage Framework for Environment-Aware Long-Horizon Vessel Trajectory Prediction（Ganeshaaraj Gnanavel，2026） | <https://arxiv.org/abs/2605.16442> | Q31 | 没有做 [C04] |
| M3-Former: Multimodal Transformer with Mixture-of-Experts for Long-Term Vessel Trajectory Prediction（Wenzhe Jin，2026） | <https://arxiv.org/abs/2609.10559> | Q31 | 没有做 [C04] |
| Mix&Fix-Net: A Dual-Stage Trajectory Prediction Model for AIS and Vision-Derived Vessel Data（Md Mahmuddun Nabi Murad，2026） | <https://arxiv.org/abs/2608.19580> | Q31 | 没有做 [C04] |
| Motion-Decoupled Dual-Stream Representation Learning for AIS-Based Vessel Trajectory Prediction（Chiming Wang，2026） | <https://mdpi-res.com/d_attachment/jmse/jmse-14-01361/article_deploy/jmse-14-01361.pdf> | Q31 | 没有做 [C04] |
| Recurrent Encoder-Decoder Networks for Vessel Trajectory Prediction with Uncertainty Estimation（Samuele Capobianco，2022） | <https://arxiv.org/abs/2205.05404> | Q31 | 没有做 [C04] |
| Robust vessel trajectory prediction under long missing gaps（Sanha Chang，2026） | <https://arxiv.org/abs/2611.37036> | Q31 | 没有做 [C04] |
| Unified Multimodal Vessel Trajectory Prediction with Explainable Navigation Intention（Rui Zhang，2025） | <https://arxiv.org/abs/2511.14265> | Q31 | 没有做 [C04] |
| Vessel Trajectory Prediction Using Robust AIS Preprocessing and Dual-Self-Attention GRU（Marilena Sinni，2025） | <https://ceur-ws.org/Vol-4128/paper4.pdf> | Q31 | 没有做 [C04] |
| Visual Trajectory Prediction of Vessels for Inland Navigation（Alexander Puzicha，2025） | <https://arxiv.org/abs/2505.00599> | Q31 | 没有做 [C04] |
| Closed-Loop Refinement and Execution for Learned Driving Planners（Huaijin Hu，2026） | <https://arxiv.org/abs/2610.00992> | Q32 | 没有做 [C04] |
| DualAD: Dual-Layer Planning for Reasoning in Autonomous Driving（Dingrui Wang，2024） | <https://arxiv.org/abs/2409.18053> | Q32 | 没有做 [C04] |
| End-to-End Learning of Driving Models with Surround-View Cameras and Route Planners（Simon Hecker，2018） | <https://arxiv.org/abs/1803.10158> | Q32 | 没有做 [C04] |
| CAST: Real-Time Motion Capture for Any Skeleton Topology（Pu Pang，2026） | <https://arxiv.org/abs/2610.14856> | Q01 | 不在分母 [C04] |
| GContextFormer: A global context-aware hybrid multi-head attention approach with scaled additive aggregation for multimodal trajectory prediction（Yuzhi Chen，2025） | <https://arxiv.org/abs/2511.18874> | Q01 | 不在分母 [C04] |
| Forecasting the Past: Gradient-Based Distribution Shift Detection in Trajectory Prediction（Michele De Vita，2026） | <https://arxiv.org/abs/2604.12425> | Q02 | 不在分母 [C04] |
| MC-DeTra: Motion-Consistent Joint Object Detection and Socially-Aware Trajectory Forecasting in Bird's-Eye-View Images（Vladislav Diuzhev，2026） | <https://arxiv.org/abs/2609.11717> | Q02 | 不在分母 [C04] |
| Multi-Body Neural Scene Flow（Kavisha Vidanapathirana，2024） | <https://arxiv.org/abs/2310.10301> | Q02 | 不在分母 [C04] |
| PPT: Pretraining with Pseudo-Labeled Trajectories for Motion Forecasting（Yihong Xu，2024） | <https://arxiv.org/abs/2412.06491> | Q02、Q27 | 不在分母 [C04] |
| Trajectory Prediction with Linguistic Representations（Yen-Ling Kuo，2022） | <https://arxiv.org/abs/2110.09741> | Q02、Q13 | 不在分母 [C04] |
| Driving Style Recognition at First Impression for Online Trajectory Prediction（Tu Xu，2022） | <https://arxiv.org/abs/2212.10737> | Q03 | 不在分母 [C04] |
| EANet: Expert Attention Network for Online Trajectory Prediction（Pengfei Yao，2023） | <https://arxiv.org/abs/2309.05683> | Q03、Q25 | 不在分母 [C04] |
| Echo Planning for Autonomous Driving: From Current Observations to Future Trajectories and Back（Jintao Sun，2026） | <https://arxiv.org/abs/2505.18945> | Q03 | 不在分母 [C04] |
| ExoTraj: A General Lower-limb Exoskeleton Assistance Policy for Complex Environments（Xiao-Yin Liu，2026） | <https://arxiv.org/abs/2606.16876> | Q03 | 不在分母 [C04] |
| Potential Aircraft Trajectory Wind Effect Computation (EP 4404016 A2)（Kevin Prosser，2024） | <https://data.epo.org/publication-server/rest/v1.2/patents/EP4404016NWA2/document.html> | Q08 | 不在分母 [C04] |
| Active Probing with Multimodal Predictions for Motion Planning（Darshan Gadginmath，2025） | <https://arxiv.org/abs/2507.09822> | Q10 | 不在分母 [C04] |
| Active Collision Avoidance System for E-Scooters in Pedestrian Environment（Xuke Yan，2023） | <https://arxiv.org/abs/2311.04383> | Q11 | 不在分母 [C04] |
| Deep Learning-Based Pedestrian Trajectory Prediction: Efficient Implementation on Lightweight Hardware（Neda Yaghoubi，2025） | <https://doi.org/10.21203/rs.3.rs-6112129/v1> | Q11、Q12 | 不在分母 [C04] |
| Hazard-anticipatory collision avoidance braking assistance system based on pedestrian motion prediction（Kazuhiro Ezawa，2014） | <https://doi.org/10.1299/jsmemovic.2014.12._2b12-1_> | Q11 | 不在分母 [C04] |
| Recurrent Aligned Network for Generalized Pedestrian Trajectory Prediction（Yonghao Dong，2024） | <https://arxiv.org/abs/2403.05810> | Q11、Q12、Q13、Q17、Q22、Q25、Q27、Q30 | 不在分母 [C04] |
| Stochastic Sampling Simulation for Pedestrian Trajectory Prediction（Cyrus Anderson，2019） | <https://arxiv.org/abs/1903.01860> | Q11、Q12 | 不在分母 [C04] |
| Toward Better Pedestrian Trajectory Predictions: The Role of Density and Time-to-Collision in Hybrid Deep-Learning Algorithms（Raphael Korbmacher，2024） | <https://doi.org/10.3390/s24072356> | Q11、Q12、Q27 | 不在分母 [C04] |
| US12441301B2 - Sequential pedestrian trajectory prediction using step attention for collision avoidance（Neda Masoud，2025） | <https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12441301> | Q11 | 不在分母 [C04] |
| Congestion-aware Multi-agent Trajectory Prediction for Collision Avoidance（Xu Xie，2021） | <https://arxiv.org/abs/2103.14231> | Q12、Q13 | 不在分母 [C04] |
| Human Trajectory Imputation Model: A Hybrid Deep Learning Approach for Pedestrian Trajectory Imputation（Barua，2025） | <https://doi.org/10.3390/app15020745> | Q12 | 不在分母 [C04] |
| Understanding Failure Modes in Pedestrian Trajectory Prediction via Interpretable Risk Analysis（Pouya Bathaei Pourmand，2026） | <https://doi.org/10.5281/zenodo.19513187> | Q12、Q17 | 不在分母 [C04] |
| An Inverse Optimal Control Approach for Trajectory Prediction of Autonomous Race Cars（Rudolf Reiter，2022） | <https://arxiv.org/abs/2204.01494> | Q13 | 不在分母 [C04] |
| Cruise Missile Target Trajectory Movement Prediction based on Optimal 3D Kalman Filter with Firefly Algorithm（Mahdi Mir，2018） | <https://arxiv.org/abs/1807.07006> | Q13、Q15、Q17、Q22、Q25、Q30、Q31 | 不在分母 [C04] |
| Decentralised Cooperative Collision Avoidance with Reference-Free Model Predictive Control and Desired Versus Planned Trajectories（Charles Wartnaby，2019） | <https://arxiv.org/abs/1904.07053> | Q13 | 不在分母 [C04] |
| Envisioning the Future, One Step at a Time（Stefan Andreas Baumann，2026） | <https://arxiv.org/abs/2604.09527> | Q13、Q15 | 不在分母 [C04] |
| Learning Representation for Anomaly Detection of Vehicle Trajectories（Ruochen Jiao，2023） | <https://arxiv.org/abs/2303.05000> | Q13、Q14、Q22、Q23、Q26、Q30 | 不在分母 [C04] |
| Location Prediction and Trajectory Optimization in Multi-UAV Application Missions（Rounak Singh，2021） | <https://doi.org/10.32469/10355/93212> | Q13 | 不在分母 [C04] |
| Simulation and Analysis of Satellite Orbital Decay and Atmospheric Re-Entry in Low Earth Orbit Using Python-Based Numerical Framework（Samandeep Kour，2026） | <https://doi.org/10.64823/ijter.2606006> | Q13 | 不在分母 [C04] |
| Efficient Motion Prediction: A Lightweight & Accurate Trajectory Prediction Model With Fast Training and Inference Speed（Alexander Prutsch，2024） | <https://arxiv.org/abs/2409.16154> | Q17 | 不在分母 [C04] |
| Human Motion Prediction using Interacting Multiple Model Filtering enhanced by a Kinematic Model（Michele Ferrari，2025） | <https://doi.org/10.5281/zenodo.17629762> | Q17 | 不在分母 [C04] |
| Human-robot collaborative object transfer using human motion prediction based on Dynamic Movement Primitives（Antonis Sidiropoulos，2019） | <https://doi.org/10.5281/zenodo.2611333> | Q17 | 不在分母 [C04] |
| Neural Interaction Energy for Multi-Agent Trajectory Prediction（Kaixin Shen，2024） | <https://arxiv.org/abs/2404.16579> | Q17 | 不在分母 [C04] |
| Situational Adaptive Motion Prediction for Firefighting Squads in Indoor Search and Rescue（Nils Mandischer，2023） | <https://arxiv.org/abs/2306.02705> | Q17 | 不在分母 [C04] |
| Vehicle Trajectory Prediction Method Based on "Current" Statistical Model and Cubature Kalman Filter（Mingjun Deng，2023） | <https://doi.org/10.3390/electronics12112464> | Q17 | 不在分母 [C04] |
| Fast Local Planning and Mapping in Unknown Off-Road Terrain（Timothy Overbye，2019） | <https://arxiv.org/abs/1910.08521> | Q19 | 不在分母 [C04] |
| Goal-Guided Graph Attention Network with Interactive State Refinement for Multi-Agent Trajectory Prediction（Wu，2024） | <https://doi.org/10.3390/s24072065> | Q22 | 不在分母 [C04] |
| PFR-HiVT: Enhancing Multi-Agent Trajectory Prediction with Progressive Feature Refinement（Yun Bai，2026） | <https://doi.org/10.3390/sym18020310> | Q22 | 不在分母 [C04] |
| Safety-Oriented Trajectory Ranking from BEV Perception Outputs（Leon Pohl，2026） | <https://arxiv.org/abs/2610.14066> | Q22、Q26 | 不在分母 [C04] |
| A Generalizable Physics-guided Causal Model for Trajectory Prediction in Autonomous Driving（Zhenyu Zong，2026） | <https://arxiv.org/abs/2602.13936> | Q23 | 不在分母 [C04] |
| Hidden Trajectories Don't Lie: Correcting Corruption Drift for Test-Time Adaptation（Amirhossein Sabour，2026） | <https://arxiv.org/abs/2610.24220> | Q24 | 不在分母 [C04] |
| Motion Style Transfer: Modular Low-Rank Adaptation for Deep Motion Forecasting（Parth Kothari，2022） | <https://arxiv.org/abs/2211.03165> | Q24 | 不在分母 [C04] |
| PROFIT: A Specialized Optimizer for Deep Fine Tuning（Anirudh S Chakravarthy，2025） | <https://arxiv.org/abs/2412.01930> | Q24 | 不在分母 [C04] |
| Online Model Adaptation with Feedforward Compensation（Abulikemu Abuduweili，2023） | <https://par.nsf.gov//servlets/purl/10566780> | Q25 | 不在分母 [C04] |
| Online Model Adaptation with Feedforward Compensation（Abulikemu Abuduweili，2023） | <https://www.ri.cmu.edu/publications/online-model-adaptation-with-feedforward-compensation> | Q25 | 不在分母 [C04] |
| Multimodal Futures and Calibrated Uncertainty in JEPA Predictors（Dheiver Francisco Santos，2026） | <https://doi.org/10.5281/zenodo.24223376> | Q26 | 不在分母 [C04] |
| When predict can also explain: few-shot prediction to select better neural latents（Kabir V. Dabholkar，2025） | <https://arxiv.org/abs/2405.14425> | Q26 | 不在分母 [C04] |
| A Real-Time Pedestrian-Vehicle Collision Risk Warning Framework at Signalized Intersections Using Trajectory Prediction and Dynamic Conflict Thresholds（Haoliang Shen，2026） | <https://doi.org/10.7250/bjrbe.2026-21.683> | Q27 | 不在分母 [C04] |
| Modified Driving Safety Field Based on Trajectory Prediction Model for Pedestrian–Vehicle Collision（Wu，2019） | <https://doi.org/10.3390/su11226254> | Q27 | 不在分母 [C04] |
| Short-Term Trajectory Prediction of Maritime Vessel Using k-Nearest Neighbor Points（Minglong Zhang，2022） | <https://doi.org/10.3390/jmse10121939> | Q30 | 不在分母 [C04] |
| The Unsupervised Method of Vessel Movement Trajectory Prediction（Chih-Wei Chen，2020） | <https://arxiv.org/abs/2007.13712> | Q31 | 不在分母 [C04] |
| Vessel Trajectory Prediction using COLREGs-aware Optimal Planning（David Kaikkonen，2026） | <https://arxiv.org/abs/2607.15969> | Q31 | 不在分母 [C04] |
| Evaluation of Large Language Models for Decision Making in Autonomous Driving（Kotaro Tanahashi，2023） | <https://arxiv.org/abs/2312.06351> | Q32 | 不在分母 [C04] |
| KKT-Inspired Learning for Balancing Safety and Progress in Driving Planners（Lechen Hu，2026） | <https://arxiv.org/abs/2612.22782> | Q32 | 不在分母 [C04] |

## 附录 B　没有正文的 163 条

| 论文 | 标识 | 状态 | 原因 |
|---|---|---|---|
| ARP-STGCN: a fast attraction–repulsion-potential based spatio-temporal graph convolutional network with imputation for pedestrian trajectory prediction（Fang，2025） | <https://doi.org/10.1007/s40747-025-02068-4> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| Aircraft trajectory prediction by local functional regression（Tastambekov，年份未列出） | <https://doi.org/10.70675/7494c627z7eaaz43ebza294za0a0fb7fc084> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| An AIS-Based Multiple Trajectory Prediction Approach for Collision Avoidance in Future Vessels（Murray，2019） | <https://doi.org/10.1115/omae2019-95963> | 只读过摘要 | 网站拒绝或返回验证页 [C04] |
| An Improved Social Force Model‐Driven Multi‐Agent Generative Adversarial Imitation Learning Framework for Pedestrian Trajectory Prediction（Zhou，2025） | <https://doi.org/10.1002/cav.70058> | 只读过摘要 | 网站拒绝或返回验证页 [C04] |
| An Intelligent Trajectory Prediction Algorithm for Reentry Glide Vehicles Based on Physics‐Informed Constraints and Prediction Error Compensation（He，2026） | <https://doi.org/10.1155/ijae/3161844> | 只读过摘要 | 网站拒绝或返回验证页 [C04] |
| CausalOrca: An ORCA-based Diagnostic Dataset for Causally-aware Multi-agent Trajectory Prediction（Anonymous，2023-05-26） | <https://doi.org/10.5281/zenodo.7973395> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| CauseGuard: Evaluating diagnostic checks and learning which to prioritise for unreliable vehicle trajectory forecasts（Yang, Peisen，2026-12-16） | <https://doi.org/10.5281/zenodo.25282582> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift（Peisen, Yang，2026-10-09） | <https://doi.org/10.5281/zenodo.23261309> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| Controllable Human Trajectory Generation Using Profile-Guided Latent Diffusion（Song，2024） | <https://doi.org/10.1145/3701736> | 只读过摘要 | 网站拒绝或返回验证页 [C04] |
| Data-Driven Goal-Based Motion Forecasting in urban environments Integrating Physics and Scene Context（Ghoul，年份未列出） | <https://doi.org/10.70675/9a4b93dfz4cd9z45b1z8b4bz3e24b1db5431> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| Deep Variational Learning for Multiple Trajectory Prediction of 360° Head Movements（Guimard, Quentin，2022-06-15） | <https://doi.org/10.1145/3524273.3528176> | 只读过摘要 | 网站拒绝或返回验证页 [C04] |
| Deep learning based trajectory prediction for autonomous vehicles（Messaoud，年份未列出） | <https://doi.org/10.70675/938e399az41f4z447czb17ezca64c38bcb7b> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| EARefiner: An Endpoint-Aligned Diffusion Trajectory Refiner via Schrödinger Bridges for Multi-Agent Trajectory Prediction（Yuxi Xue，2026） | <https://neurips.cc/virtual/2026/poster/154766> | 只读过摘要 | OpenReview 返回验证页；会议页只有摘要，代码仓库只有说明 [C04] |
| Forward collision warning system for motorcyclist using smart phone sensors based on time-to-collision and trajectory prediction（Lim，2021） | <https://doi.org/10.1108/jicv-11-2020-0014> | 只读过摘要 | 网站拒绝或返回验证页 [C04] |
| HTIM: A Hybrid Deep Learning Approach For Pedestrian Trajectory Imputation（Barua，2024） | <https://doi.org/10.20944/preprints202405.2175.v1> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| Human motion trajectory prediction for robot navigation（Amirian，年份未列出） | <https://doi.org/10.70675/689f1307z75c9z46b0za1ffz9c739a9dc6fa> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| Machine learning for aircraft trajectory prediction: a solution for pre-tactical air traffic flow management（Mateos Villar，年份未列出） | <https://doi.org/10.5821/dissertation-2117-380808> | 只读过摘要 | 网站没有答复 [C04] |
| Meta Motion Sense and Motion Trajectory Prediction（Yuan, Zhongyi，2025-08-20） | <https://doi.org/10.5281/zenodo.16908014> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation（Peisen, Yang，2026-10-09） | <https://doi.org/10.5281/zenodo.23266553> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| Non-parametric high confidence interval prediction : application to aircraft trajectory prediction（Ghasemi Hamed，年份未列出） | <https://doi.org/10.70675/5c336b77z924cz4c5fzb24cz441c1252b98c> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| Onboard UAV State Estimation and Trajectory Prediction Using Multi-Task Reservoir Computing（Souli, Nicolas，2025-05-27） | <https://doi.org/10.1109/ICUAS65942.2025.11007856> | 只读过摘要 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Online prediction of novel trajectories using a library of movement primitives（Oikonomou, Paris，2024-08-27） | <https://doi.org/10.1109/ICDL61372.2024.10644595> | 只读过摘要 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Pedestrian Trajectory Prediction with Deep Learning Transformers and Kalman Filters（Sol Strozberg，2024） | <https://doi.org/10.32920/25613349> | 只读过摘要 | 网站拒绝或返回验证页 [C04] |
| Pedestrian trajectory prediction method based on the Social-LSTM model for vehicle collision（Han，2023） | <https://doi.org/10.1093/tse/tdad044> | 只读过摘要 | 网站拒绝或返回验证页 [C04] |
| Polynomial Regression-Augmented End-to-End Planner for Trajectory Prediction（Fenollosa, Saúl，2025-07-16） | <https://doi.org/10.5281/zenodo.15979382> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| Real-Time Optimal Trajectory Planning for Autonomous Driving with Collision Avoidance Using Convex Optimization（Li，2023） | <https://doi.org/10.1007/s42154-023-00222-7> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| ScaleCanon: Agent-Specific Motion-Scale Reconditioning for Canonical Pedestrian Trajectory Forecasting（Huang，2026） | <https://doi.org/10.2139/ssrn.7493758> | 只读过摘要 | 网站拒绝或返回验证页 [C04] |
| Selection Bias from Future-Dependent Target Eligibility in Motion-Forecasting Evaluation — Reproduction code（Peisen Yang，2026） | <https://doi.org/10.5281/zenodo.23009640> | 只读过摘要 | 文件受限，页面只有说明 [C04] |
| Selective Few-Shot Test-Time Residual Correction for Frozen Forecast Generators（Yudistira，2026） | <https://doi.org/10.2139/ssrn.6741277> | 只读过摘要 | SSRN，连续三次拒绝，没有再逐篇请求 [C04] |
| UAV State Estimation and Trajectory Prediction using Transformer-based Neural Networks and Feature-based Visual Odometry（Grigoriou, Yiannis，2025-05-27） | <https://doi.org/10.1109/SMC58881.2025.11343560> | 只读过摘要 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Using context-cues and interaction for traffic-agent trajectory prediction（Palli Thazha，年份未列出） | <https://doi.org/10.70675/e5c4b99bz5ad4z4457zb55ez9fd136236c26> | 只读过摘要 | 页面能打开，但没有正文 [C04] |
| ViRLA-TCP: A Visual Residual Linear Attention Network for Vehicle–VRU Interaction Behavior Prediction and Trajectory-Based Conflict Potential Assessment in Right-Turn Areas（Zeng，2026） | <https://doi.org/10.2139/ssrn.7196895> | 只读过摘要 | SSRN，连续三次拒绝，没有再逐篇请求 [C04] |
| 4d Aircraft Trajectory Prediction Based on Generative Deep Learning（Haoyuan，2023） | <https://doi.org/10.2139/ssrn.4436292> | 未能访问 | SSRN，连续三次拒绝，没有再逐篇请求 [C04] |
| A 3D human motion refinement method based on sparse motion bases selection（Wang，2016） | <https://doi.org/10.1145/2915926.2915943> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| A CNN-GRU Based Hybrid Approach for Pedestrian Trajectory Prediction（Archana，2024） | <https://doi.org/10.1109/iccsp60870.2024.10543327> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| A Cross-Dimensional Attention Mechanism for Pedestrian Trajectory Forecasting（Bian，2025） | <https://doi.org/10.1109/access.2025.3576890> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| A Lightweight Human Trajectory Prediction Model for Efficient Multi-Agent Motion Forecasting（Iftikhar，2026） | <https://doi.org/10.1109/icsse70735.2026.11718762> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| A Mamba-SSM Residual Framework for Maneuvering UAV Trajectory Prediction Under Synthetic Imperfect Observations（Wang，2026） | <https://doi.org/10.1109/icus70319.2026.11801677> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| A Model-Agnostic Hierarchical Framework Towards Trajectory Prediction（Qian，2025） | <https://doi.org/10.1007/s11390-023-3013-4> | 未能访问 | 页面能打开，但没有正文 [C04] |
| A Multiple-Output Hybrid Ship Trajectory Predictor With Consideration for Future Command Assumption（Kanazawa，2021） | <https://doi.org/10.1109/jsen.2021.3119069> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| A Physics-Informed Deep Residual Learning Framework for Pedestrian Trajectory Prediction（Wu，2025） | <https://doi.org/10.1109/dsis67228.2025.11390588> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| A Probabilistic Model for Long-Term Trajectory Prediction in Multi-Agent Systems（Cui，2023） | <https://doi.org/10.1109/icite59717.2023.10733912> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| A data-driven social force-GRU attention-transformer for pedestrian trajectory prediction（Pang，2026） | <https://doi.org/10.1016/j.dsp.2025.105670> | 未能访问 | 页面能打开，但没有正文 [C04] |
| A deep multimodal network for multi-task trajectory prediction（Lei，2025） | <https://doi.org/10.1016/j.inffus.2024.102597> | 未能访问 | 页面能打开，但没有正文 [C04] |
| A motion conditioned diffusion model for real-time hand trajectory semantic prediction（Jian，2024） | <https://doi.org/10.1007/s11554-024-01591-w> | 未能访问 | 页面能打开，但没有正文 [C04] |
| A novel multi-agent trajectory prediction method for maneuver and collision optimization（Di，2026） | <https://doi.org/10.1080/21680566.2025.2609608> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| AEFNet:Adaptive EEG-EMG Bimodal Fusion Network for Hand Trajectory Prediction（Zhu，2025） | <https://doi.org/10.2139/ssrn.5564919> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| AIS-based vessel trajectory prediction（Hexeberg，2017） | <https://doi.org/10.23919/icif.2017.8009762> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| ARNet: Adaptive Refinement Network Using Context Filter for Motion Forecasting（Chen，2024） | <https://doi.org/10.1109/cvci63518.2024.10830267> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Advancing Human Trajectory Prediction Through Multimodal, Efficient, and Online Forecasting（Sun，年份未列出） | <https://doi.org/10.14711/thesis-hdl174795> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Agents-Separated Prediction-Former: A Novel Multi-Agent Trajectory Prediction Model Based on Transformer with 2D Input（Zeng，2022） | <https://doi.org/10.1061/9780784484326.018> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Aircraft Trajectory Prediction Based on Residual Recurrent Neural Networks（Fan，2023） | <https://doi.org/10.1109/eebda56825.2023.10090482> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| An Intent-Based Trajectory Prediction Algorithm for Air Traffic Control（Lovera Yepes，2005） | <https://doi.org/10.2514/6.2005-5824> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| An adaptive motion prediction model for trajectory planner systems（Elnagar，年份未列出） | <https://doi.org/10.1109/robot.2003.1241959> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Bicycle-based collision prevention system using pedestrian trajectory prediction（Yamaguchi，2022） | <https://doi.org/10.1109/candarw57323.2022.00013> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| CARM-Diff: a cross-attention guided diffusion model for game trajectory prediction（Zhang，2025） | <https://doi.org/10.1007/s10489-025-07019-7> | 未能访问 | 页面能打开，但没有正文 [C04] |
| CORTEX: Cooperative Occlusion- Resilient Trajectory Execution via Request-Aware V2I Fusion（Daneshvar，2026） | <https://doi.org/10.1109/access.2026.3734682> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| CR-LSTM: Collision-prior Guided Social Refinement for Pedestrian Trajectory Prediction（Su，2021） | <https://doi.org/10.1109/iros51168.2021.9636722> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Cloud Trajectory Correction Prediction Method Combining Lightweight Tracking and Historical Information Feedback（Chen，2024） | <https://doi.org/10.1109/access.2024.3506853> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Collision probability assessment based on uncertainty prediction of ship trajectories（Rong，2019） | <https://doi.org/10.1201/9781003002420-36> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Condition-Aware Trajectory Prediction via Velocity-Aware Model Selection（Sirin，2026） | <https://doi.org/10.1109/access.2026.3744425> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Context Modelling for Single and Multi Agent Trajectory Prediction（Warnakulasuriya，年份未列出） | <https://doi.org/10.5204/thesis.eprints.128480> | 未能访问 | 网站没有答复 [C04] |
| Correction: Conditioning Aircraft Trajectory Prediction on Meteorological Data with a Physics-Informed Machine Learning Approach（Hodgkin，2026） | <https://doi.org/10.2514/6.2026-1792.c1> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| Correction: Fast Surrogate Models for Adaptive Aircraft Trajectory Prediction in en Route Airspace（Pepper，2026） | <https://doi.org/10.2514/6.2026-1611.c1> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| Diff-Refiner: Enhancing Multi-Agent Trajectory Prediction with a Plug-and-Play Diffusion Refiner（Zhou，2025） | <https://doi.org/10.1109/icra55743.2025.11127226> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Diffusion scheduling-based stochastic trajectory prediction with time-frequency analysis（Ma，2026） | <https://doi.org/10.1016/j.knosys.2026.117014> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Dynamic obstacles trajectory prediction and collision avoidance of USV（Wang，2017） | <https://doi.org/10.23919/chicc.2017.8027807> | 未能访问 | IEEE（10.23919 开头），连续三次拒绝，没有再逐篇请求 [C04] |
| Efficacy of Early and Late Spatio-Temporal Fusion in LSTM Models for Vehicle Trajectory Prediction（Vora，2025） | <https://doi.org/10.1109/itsc60802.2025.11423765> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| En-route flight trajectory prediction for conflict avoidance and traffic management（Chatterji，1996） | <https://doi.org/10.2514/6.1996-3766> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| Enabling data-efficient trajectory prediction via coreset selection（Yang，年份未列出） | <https://doi.org/10.17760/d20705207> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Energy-guided diffusion for socially plausible multiagent trajectory prediction（Wang，2026） | <https://doi.org/10.1117/12.3118815> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Energy-optimization-based agent motion model: a hybrid approach integrating data-driven methods and trajectory prediction for intersection traffic simulation（Zhang，2025） | <https://doi.org/10.1117/12.3059242> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Enhancing trajectory prediction of Simultaneous Collision Avoidance and Interaction modelling through parameter learning using Machine Learning（Lohanathen，2023） | <https://doi.org/10.1109/mercon60487.2023.10355471> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Extended Kalman Filter Trajectory Prediction Method Based on Constant Angular Velocity and Velocity Kinematics Model（Wang，2023） | <https://doi.org/10.23919/ccc58697.2023.10240910> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| FORT-RAJ: A Hybrid Fisheye Model for Real-Time Pedestrian Trajectory Prediction（Amrouche，2024） | <https://doi.org/10.1109/icfsp62546.2024.10785416> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Figure 3: An example of a scenario where choosing an action based on predicted trajectories can lead to a collision between agents.（作者未列出，年份未列出） | <https://doi.org/10.7717/peerj-cs.2220/fig-3> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Figure 6: Accuracy of the pedestrian trajectory prediction for each robot motion.（作者未列出，年份未列出） | <https://doi.org/10.7717/peerjcs.1641/fig-6> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| General aircraft 4D flight trajectory prediction method based on data fusion（Li，2015） | <https://doi.org/10.1109/icmlc.2015.7340940> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Graph-CFRNet: contextual fusion refinement for multi-agent trajectory prediction in autonomous driving（Hu，2026） | <https://doi.org/10.1007/s00530-026-02452-1> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Ground speed error rate estimation for improved enroute aircraft trajectory prediction（Jardin，1997） | <https://doi.org/10.2514/6.1997-3544> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| HINT: Hierarchical Interaction Network with Iterative Trajectory Refinement for Multi-Agent Motion Forecasting（Li，2026） | <https://doi.org/10.1109/tvt.2026.3744535> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| HiGoalNet: hierarchical goal-conditioned network with multimodal attention for real-time pedestrian trajectory prediction（Zheng，2026） | <https://doi.org/10.1007/s11760-025-05080-w> | 未能访问 | 页面能打开，但没有正文 [C04] |
| High-Speed Prediction of Air Traffic for Real-Time Decision Support（Tandale，2011） | <https://doi.org/10.2514/6.2011-6660> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| Hybrid Trajectory Prediction for Non-Cooperative UAS Using Probabilistic LSTM-IMM Fusion（Yu，2026） | <https://doi.org/10.1109/icuas69441.2026.11598739> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Improved Ground Trajectory Prediction by Multi-Aircraft Track Fusion for Air Traffic Control（Lymperopoulos，2009） | <https://doi.org/10.2514/6.2009-5784> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Improved Multi-Aircraft Ground Trajectory Prediction for Air Traffic Control（Lymperopoulos，2010） | <https://doi.org/10.2514/1.46190> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Improved Trajectory Prediction for Air Traffic Management by Simulation of Guidance Logic and Inferred Aircraft Intent using Existing Data-Link Technology（Bronsvoort，2012） | <https://doi.org/10.2514/6.2012-4928> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| Integrating Pedestrian Simulation into Early Building Design: A Deep Learning Approach for Trajectory Prediction（Berggold，2025） | <https://doi.org/10.1061/9780784486122.017> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| LONG RANGE TRAJECTORY PREDICTION ERRORS FOR LEAST SQUARES SMOOTHING（Blum，1969） | <https://doi.org/10.21236/ad0701801> | 未能访问 | 网站没有答复 [C04] |
| Lane-driven and goal-focused refinement transformer for multimodal trajectory prediction（Bharilya，2027） | <https://doi.org/10.1016/j.inffus.2026.104640> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Learning Implicit Map Representations from Trajectories: An Enhanced Map-Free Framework for Motion Forecasting（Gao，2025） | <https://doi.org/10.1109/smc58881.2025.11343727> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| MEG feature selection in movement trajectory prediction（Tsunehiro，2010） | <https://doi.org/10.3389/conf.fnins.2010.06.00259> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Machine Learning Approach for Aircraft Performance Model Parameter Estimation for Trajectory Prediction Applications（Rohani，2023） | <https://doi.org/10.1109/dasc58513.2023.10311271> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Main Content（作者未列出，年份未列出） | <https://ch.mathworks.com/help/nav/ref/trajectoryoptimalfrenet.plan.html> | 未能访问 | 页面能打开，但没有正文 [C04] |
| MambaDiff: State-Space and Attention Guided Diffusion Networks for Multi-step Trajectory Prediction of Combat Aircraft（Zhang，2025） | <https://doi.org/10.2139/ssrn.5622641> | 未能访问 | SSRN，连续三次拒绝，没有再逐篇请求 [C04] |
| Meta-Learning Guided by Physics-Based Residual Priors: A Plug-and-Play Training Strategy for Lightweight Car-following Models（Hu，2025） | <https://doi.org/10.2139/ssrn.5437727> | 未能访问 | SSRN，连续三次拒绝，没有再逐篇请求 [C04] |
| Modeling Crash Avoidance Behaviors in Vehicle-Pedestrian Near-Miss Scenarios: Curvilinear Time-to-Collision and Mamba-Driven Deep Reinforcement Learning（Pu，2024） | <https://doi.org/10.2139/ssrn.5030125> | 未能访问 | SSRN，连续三次拒绝，没有再逐篇请求 [C04] |
| Multi-data source trajectory post-fusion based on sliding clustering in the Internet of Vehicles（Huang，2022） | <https://doi.org/10.1117/12.2627838> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Multivehicle cooperative trajectory prediction at urban intersections based on dual-stream temporal-spatial attention fusion（Liu，2025） | <https://doi.org/10.1117/12.3086276> | 未能访问 | 页面能打开，但没有正文 [C04] |
| OCMA D accepted version（作者未列出，年份未列出） | <https://eprints.soton.ac.uk/511430/1/OCMA-D-accepted_version.pdf> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Obstacle Avoidance Method for Mobile Robots Based on Pedestrian Trajectory Prediction（An，2026） | <https://doi.org/10.1109/iccea69962.2026.11743629> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Online Aerial Target Trajectory Prediction Using Multiple Model-Based Filter（Lin，2024） | <https://doi.org/10.1109/icus61736.2024.10839977> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Online Multiple Outputs Least-Squares Support Vector Regression Model of Ship Trajectory Prediction Based on Automatic Information System Data and Selection Mechanism（Liu，2020） | <https://doi.org/10.1109/access.2020.3018749> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| PG-RDM: Physics-Guided Residual Diffusion Model for Multimodal Vehicle Trajectory Prediction（Li，2026） | <https://doi.org/10.1016/j.physa.2026.132248> | 未能访问 | 页面能打开，但没有正文 [C04] |
| PIRR: Physics-Informed Residual Reward Re-Ranking for Safety-Aware Multimodal Trajectory Prediction（Zhou，2026） | <https://doi.org/10.1109/icus70319.2026.11800751> | 未能访问 | IEEE 拒绝，没有找到公开副本 [C04] |
| Pedestrian Behavior Prediction based on Motion Patterns for Vehicle-to-Pedestrian Collision Avoidance（Chen，2008） | <https://doi.org/10.1109/itsc.2008.4732644> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Pedestrian Crossing Trajectory Prediction Method Based on Deep Learning（Zhang，2024） | <https://doi.org/10.1109/ispcem64498.2024.00018> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Pedestrian Motion Trajectory Prediction With Stereo-Based 3D Deep Pose Estimation and Trajectory Learning（Zhong，2020） | <https://doi.org/10.1109/access.2020.2969994> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Pedestrian Trajectory Forecasting in Videos（Dadwaria，2022） | <https://doi.org/10.1109/soli57430.2022.10294678> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Pedestrian Trajectory Prediction with MLP-social-GRU（Zhang，2021） | <https://doi.org/10.1145/3457682.3457737> | 未能访问 | ACM，连续三次拒绝，没有再逐篇请求 [C04] |
| Pedestrian-Collision Avoidance Strategy Using Deep Neural Network（Rajagobal，2024） | <https://doi.org/10.1109/icca62237.2024.10928167> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Physics-Aware Residual Variational Autoencoder for 3D UAV Trajectory Prediction（Li，2026） | <https://doi.org/10.1109/infocom59046.2026.11571194> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Physics-Based and Parametric Trajectory Prediction Performance Comparison for Traffic Flow Management（Murphy，2003） | <https://doi.org/10.2514/6.2003-5629> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| Physics-Guided Versatile Trajectory Generation Based on BERT（Choi，2025） | <https://doi.org/10.2514/6.2025-1939> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| Potential aircraft trajectory wind effect computation（作者未列出，年份未列出） | <https://patents.justia.com/patent/10967986> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Predictive Framework for Space Debris Trajectory Forecasting and Collision Avoidance（Correa，2025） | <https://doi.org/10.52202/083079-0113> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Probabilistic Trajectory Prediction and Conflict Detection for Air Traffic Control（Liu，2011） | <https://doi.org/10.2514/1.53645> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| Processing math: 100%（作者未列出，年份未列出） | <https://ieeexplore.ieee.org/document/9081804> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Pseudo-future perception-driven gated intention residual network for multi-vessel trajectory prediction（Yuan，2026） | <https://doi.org/10.1016/j.oceaneng.2026.127648> | 未能访问 | 页面能打开，但没有正文 [C04] |
| RECUP Net: RECUrsive Prediction Network for Surrounding Vehicle Trajectory Prediction with Future Trajectory Feedback（Kim，2020） | <https://doi.org/10.1109/itsc45102.2020.9294381> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Real time trajectory prediction for collision risk estimation between vehicles（Ammoun，2009） | <https://doi.org/10.1109/iccp.2009.5284727> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Reducing Aircraft Climb Trajectory Prediction Errors with Top-of-Climb Data（Thipphavong，2013） | <https://doi.org/10.2514/6.2013-5129> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| Refine³: A Triple-Refinement Framework for Trajectory Prediction via Directional-Dynamic Decomposition in Autonomous Driving（Liu，2026） | <https://doi.org/10.2139/ssrn.6115036> | 未能访问 | SSRN，连续三次拒绝，没有再逐篇请求 [C04] |
| Research on collision avoidance control of autonomous vehicles based on pedestrian trajectory prediction（Wu，2026） | <https://doi.org/10.1016/j.displa.2026.103474> | 未能访问 | 页面能打开，但没有正文 [C04] |
| SD-GFA: A Spatio-Dynamic Decoupling and Gated Fusion Attention Transformer for Vessel Trajectory Prediction（Jin，2026） | <https://doi.org/10.1109/cscwd68734.2026.11581480> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Sensitivity of Trajectory Prediction in Air Traffic Management（Jackson，1999） | <https://doi.org/10.2514/2.4398> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| Short-term trajectory prediction methods（Chatterji，1999） | <https://doi.org/10.2514/6.1999-4233> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| Social Force Model-Based Adaptive Parameters Collision Avoidance Method Considering Motion Uncertainty of the Pedestrian（Zhang，2024） | <https://doi.org/10.1109/access.2023.3347779> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Social Transformer: A Pedestrian Trajectory Prediction Method based on Social Feature Processing Using Transformer（Wen，2022） | <https://doi.org/10.1109/ijcnn55064.2022.9891949> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Store Separation Trajectory Clusters from Machine Learning（Gothard，2022） | <https://doi.org/10.2514/1.c036261> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| Strategic Aircraft Trajectory Prediction Uncertainty and Statistical Sector Traffic Load Modeling（Mueller，2002） | <https://doi.org/10.2514/6.2002-4765> | 未能访问 | AIAA，连续三次拒绝，没有再逐篇请求 [C04] |
| TTC-SLSTM: Human Trajectory Prediction Using Time-to-Collision Interaction Energy（Dang，2023） | <https://doi.org/10.1109/kse59128.2023.10299443> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Temporal lane filtering and guided refinement for multimodal trajectory prediction in autonomous driving（Bharilya，2027） | <https://doi.org/10.1016/j.neucom.2026.135899> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Traffic Agent Trajectory Prediction Using a Time Sequence Deep Learning Model with Trajectory Mapping for Autonomous Driving（Hsu，2021） | <https://doi.org/10.1109/icce-tw52618.2021.9603003> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| TrajDiffRefine: refinement of spatio-temporal stochastic trajectory prediction via diffusion（Tan，2025） | <https://doi.org/10.1007/s10489-025-06805-7> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Trajectory Flight-Time Prediction based on Machine Learning for Unmanned Traffic Management（Conte，2020） | <https://doi.org/10.1109/dasc50938.2020.9256513> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Trajectory Optimization of Target Motion Based on Interactive Multiple Model and Covariance Kalman Filter（Guo，2023） | <https://doi.org/10.1109/grsm60169.2023.10425623> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Trajectory Prediction Network for Future Anticipation of Ships（Dijt，2020） | <https://doi.org/10.1145/3372278.3390676> | 未能访问 | ACM，连续三次拒绝，没有再逐篇请求 [C04] |
| Trajectory Prediction and Online Tracking of Pedestrian Multi-Objective Tracking Based on Selective State Space Model（Deng，2026） | <https://doi.org/10.1109/spccs69331.2026.11588613> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Trajectory Prediction for V2X Collision Warning Using Pruned Transformer Model（Tan，2024） | <https://doi.org/10.1109/icmsp64464.2024.10866990> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Trajectory Prediction via Velocity Profile-Based Dynamic Model Selection（Sirin，2026） | <https://doi.org/10.1109/siu71813.2026.11636934> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Trajectory Prediction with Motion Control Model and Temporal Evolution Fusion for Multi-Agent Flocking Control Under Communication Attacks（Xiao，2026） | <https://doi.org/10.1109/jiot.2026.3755086> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Trajectory prediction through deep reinforcement learning in unity（Singh，年份未列出） | <https://doi.org/10.17760/d20409518> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| US 12,441,301 B2（作者未列出，年份未列出） | <https://patentsgazette.uspto.gov/week41/OG/html/1539-2/US12441301-20251014.html> | 未能访问 | 网站没有答复 [C04] |
| Uncertainty-Aware Recurrent Encoder-Decoder Networks for Vessel Trajectory Prediction（Capobianco，2021） | <https://doi.org/10.23919/fusion49465.2021.9626839> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Uncertainty-aware pedestrian trajectory forecasting with a feature-augmented gated recurrent unit（Zhang，2026） | <https://doi.org/10.1007/s00530-026-02458-9> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Unmanned Aerial Vehicle Collision Avoidance Trajectory Planning Based on Steering Geometry Model（Sun，2024） | <https://doi.org/10.1109/cipae64326.2024.00069> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Using Quantum hybrid join prediction model to predict future trajectory motion during transit train movement（Prabhu，2023） | <https://doi.org/10.1016/j.measen.2023.100786> | 未能访问 | 页面能打开，但没有正文 [C04] |
| VGA: A Virtual-interaction-force Graph Attention Model for Agent Trajectory Prediction in Traffic Scenarios（Xing，2024） | <https://doi.org/10.1109/iv55156.2024.10588646> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Vehicle Trajectory Prediction Based on Triplet Refinement LSTM（Gao，2023） | <https://doi.org/10.1109/cvci59596.2023.10397458> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Vehicle Trajectory Prediction Method Based on Intention-Prediction Feedback and Residual Correction（Hu，2026） | <https://doi.org/10.1109/icus70319.2026.11801745> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Vehicle motion recognition method based on vehicle road fusion information（Chen，2024） | <https://doi.org/10.1016/b978-0-443-27316-2.00004-1> | 未能访问 | 页面能打开，但没有正文 [C04] |
| Vehicle trajectory prediction based on motion model and maneuver recognition（Houenou，2013） | <https://doi.org/10.1109/iros.2013.6696982> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Vessel Trajectory Prediction Method Based on LSTM Model（Wang，2024） | <https://doi.org/10.1109/icsece61636.2024.10729319> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| Vessel Trajectory Prediction Using Historical AIS Data（Charla，2000） | <https://doi.org/10.15760/etd.7500> | 未能访问 | 页面能打开，但没有正文 [C04] |
| VesselPrediction journal velocity final v（作者未列出，年份未列出） | <https://orbilu.uni.lu/bitstream/10993/67330/1/VesselPrediction_journal_velocity_final_v.pdf> | 未能访问 | 网站没有答复 [C04] |
| Vi-Lstm: Vessel Trajectory Prediction Using Vessel Influence Lstm with Uncertainty Estimation（Guo，2024） | <https://doi.org/10.2139/ssrn.4968849> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Vision Meets Constraints: Correcting Stray Trajectory by Utilizing Road Constraints（作者未列出，年份未列出） | <https://trid.trb.org/View/2761447> | 未能访问 | 网站没有答复 [C04] |
| Visual-Angle Attention Predictor: A Multi-Agent Trajectory Predictor Based on Variational Auto-Encoder（Gui，2022） | <https://doi.org/10.1061/9780784484265.081> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Wind Forecast Error and Trajectory Prediction for En-Route Scheduling（Tino，2009） | <https://doi.org/10.2514/6.2009-5785> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| Wind networking applied to aircraft trajectory prediction（Legrand，2015） | <https://doi.org/10.1109/dasc.2015.7311499> | 未能访问 | IEEE，连续三次拒绝，没有再逐篇请求 [C04] |
| doi:10.7287/peerj.preprints.27703/supp-1（作者未列出，年份未列出） | <https://doi.org/10.7287/peerj.preprints.27703/supp-1> | 未能访问 | 网站拒绝或返回验证页 [C04] |
| doi:10.7287/peerj.preprints.27703v1/supp-1（作者未列出，年份未列出） | <https://doi.org/10.7287/peerj.preprints.27703v1/supp-1> | 未能访问 | 网站拒绝或返回验证页 [C04] |

```claims
C01 | sha | T5\cl_mainline_novelty_gate_20261223\SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md | 5b2e76d9b12fae6edacf3e6cd6399dc429297d57c578b2df89f02587583b2687
C02 | sha | T5\cl_mainline_novelty_deep_20261223\out2\ACCEPTANCE_PLAN_NOVELTY_DEEP_SUPP01_20261223.md | c4ed54329506b838f86dd5757fca6759843414a207291a7acdab9eaaf0d6c72a
C03 | sha | T5\cl_mainline_novelty_deep_20261223\out2\SEARCH_LOG_NOVELTY_DEEP_SUPP01_20261223.json | 26cfe6b571fe918ba5faa53e460aa9c881a5c211a28263b60b5217cce875adc4
C04 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\readings.json | 2c2ac03f8c2a2dd9295ac1e012af530a3438e23d4db5d03e6532b03da9692813
C05 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\screen.json | e9898ecec1e47bf0851e8a7f48df39c3edbf5ea7f32a1b191287f9e78d287d45
C06 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\searchlog_rerun_all.jsonl | c5f726abacecdd6266691a1dd99526b1938b6236f95526278f01523c9edf7468
C07 | sha | T5\cl_mainline_novelty_deep_20261223\out\records\CRITERIA_v1.md | 1a2cfa646937c11b745651b611b7ebe9862851589ab90334b93bb220f1b27356
C08 | sha | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 8779889d864e9bdab9410ad633ae246f611555d0e8058b5279bec38c0730d6b0
C09 | sha | T5\cl_mainline_novelty_deep_20261223\out\SEARCH_LOG_NOVELTY_DEEP_20261223.json | 33e1888ecb21b5d3bfb6904e1709a669ca9137857efffb45c41856c40b371f66
C10 | line | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 7 | contains "32 never answered by any keyword channel"
C11 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\second_raw.json | 89243e8fe5ebd46b437a6a836b039d5fe1006a13efaf799c55172a5e70ad15d1
C12 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\slips.md | 5554bee0bb770b605f450a209f407d6a641869295465ed0357da0524db9d22bf
C13 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\scan_paths.txt | 404464f17d72a4a9b46c38a2a83903a81819a6c4803b9a4c8e647b056ffc221a
C14 | sha | T5\cl_mainline_novelty_deep_20261223\out2\tools\checks.py | 7196cc13e58f72237aaac36db57d38feab3831131944d9db7b89e49420feb8c3
C15 | sha | T5\cl_mainline_novelty_deep_20261223\out2\tools\run_checks.py | 7ccdd8ecdd77bf179e6233f8bfb8990a829133e88cdecd730fae927c71d9ec2b
C16 | sha | T5\cl_mainline_novelty_deep_20261223\out2\tools\run_checks_v2.py | 22d6f7d666cdacb7b442cc8b42d3bb115b24ada739c274fe2a541d08a3628074
C17 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\checks\r2_v1\SUMMARY.txt | 14350cce2a440e6b11ec82df5ef4f14f40e3db5eafae53a40fcdd5bfcdccdb18
C18 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\checks\r3_v2_p4\SUMMARY.txt | b4789f182fc7250ad178f8d13ecf381df3f4926d754a2a84e6d97a01805c36be
C45 | sha | T5\cl_mainline_novelty_gate_20261223\RULING01_NOVELTY_SUPP01_REGATE_20261224.md | 4c3832638208a8584e12fc70150eb81183b2831a325645e10d9c1f9992446e40
C46 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\renumber.txt | 4059fc03d8c2ef666cc6fa4f033f19597233a00663882d4b4735c1e8fe9f18f0
C47 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\card_line_basis.txt | 2fb3ea6b29083784367a7669f3b8deaebbe32e3e4d41ef94eac6e0cc90ac122d
C48 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\cr_archives.txt | c8e60936563875d2ffab6e39e3db41aa60e507d1e9eca786fa8afd7cc2977581
C49 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\gate_report_1.txt | 1cf92fb586686362bee6b88e8a8e58ee8b5d304bf8129c0a8c44967b92027ba3
C50 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\gate_report_2.txt | 36e38728aa819d9a7cbcb7c32c086c8345f1b56756c4c899098eee99e6621e34
C54 | sha | T5\cl_mainline_novelty_deep_20261223\out2\records\gate_report_3.txt | 908f5e8a667b105463e36862c98ae4f2e6357fde567efd8b001b7d0ce6059069
C51 | sha | T5\cl_mainline_novelty_deep_20261223\out\tools\locate.py | 63e41d03d0ed33eba9592f11b111859ee910764960109c5cc92ed0460109f331
C52 | sha | T5\cl_mainline_novelty_deep_20261223\out\tools\fzfind.py | b2aa02bb310addf2f4e4af166adf71538aa7f688c5d73eec3b41d107ef825219
C53 | line | T5\cl_mainline_novelty_gate_20261223\CLAIMS_RULING01_NOVELTY_SUPP01_REGATE_20261224_3.txt | 16 | contains "RESULT: PASS"
C19 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C20 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1825\text.txt | 865 | contains "87.976"
C21 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w2312\text.txt | 1112 | contains "0.4221"
C22 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w2376\text.txt | 910 | contains "0.905"
C23 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w2364\text.txt | 974 | contains "1.34"
C24 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\n_retromotion\text.txt | 785 | contains "0.23"
C25 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w0231\text.txt | 656 | contains "0.26"
C26 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w0115\text.txt | 739 | contains "0.998"
C27 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w0490\text.txt | 660 | contains "2.19"
C28 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w0483\text.txt | 682 | contains "18.03"
C29 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1757\text.txt | 540 | contains "107.34"
C30 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1084\text.txt | 1201 | contains "435"
C31 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w2424\text.txt | 2251 | contains "1.15"
C32 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1196\text.txt | 918 | contains "0.31"
C33 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1108\text.txt | 513 | contains "12.50"
C34 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1250\text.txt | 654 | contains "90.5"
C35 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1500\text.txt | 1929 | contains "58.5"
C36 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1345\text.txt | 662 | contains "72.0975"
C37 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1494\text.txt | 1215 | contains "16.4"
C38 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w2397\text.txt | 1016 | contains "85.35"
C39 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1244\text.txt | 403 | contains "3.12"
C40 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w0043\text.txt | 1465 | contains "0.566"
C41 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w2128\text.txt | 784 | contains "0.4"
C42 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w0864\text.txt | 446 | contains "1426"
C43 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1774\text.txt | 395 | contains "148.57"
C44 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w2402\text.txt | 2258 | contains "48.2"
N01 | nocode | 分级说明，沿用补充件
N02 | nocode | 说明本报告的用语或做法，不描述已有代码
N03 | nocode | 本会话记录里的时间或条数
N11 | nocode | S-A01 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：32.038, 36.528, 40.327, 46.128, 87.976, 88.024, 88.184, 88.589
N12 | nocode | S-B01 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：0.3613, 0.3640, 0.3838, 0.3892, 0.3923, 0.3925, 0.3945, 0.4122, 0.4150, 0.4187, 0.4221, 0.4224, 0.4472, 0.4603, 0.4673
N13 | nocode | S-B02 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：0.173, 0.223, 0.281, 0.286, 0.327, 0.696, 0.775, 0.843, 0.852, 0.905, 1.351, 1.56, 1.793, 1.814, 1.982
N14 | nocode | S-B03 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：0.17, 0.33, 0.35, 0.65, 1.34, 1.81, 14.38, 16.35, 20.65, 32.35, 46.46, 7.69
N15 | nocode | S-B04 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：0.18, 0.21, 0.23, 0.64, 0.76, 0.85, 0.91
N16 | nocode | S-B05 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：0.20, 0.21, 0.25, 0.26, 0.39, 0.40, 0.51, 0.53
N17 | nocode | S-B06 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：0.523, 0.868, 0.891, 0.998, 2.492, 3.830, 4.995, 6.641
N18 | nocode | S-B07 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：1.82, 1.96, 12.02, 2.19, 4.32, 4.51, 5.10, 5.58
N19 | nocode | S-B08 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：15.14, 18.03, 23.79, 24.91, 29.34, 29.71, 43.48, 48.30
N20 | nocode | S-B09 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：107.34, 41.17, 46.89, 48.02, 52.36, 52.46, 80.44, 93.88
N21 | nocode | S-B11 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：0.877, 1.15, 1.19, 12.8, 5.3, 5.7, 9.91
N22 | nocode | S-B12 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：0.31, 0.55, 0.62, 0.66, 5.5
N23 | nocode | S-B13 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：12.50, 13.33, 17.36, 25.83, 26.32, 38.75, 40.42, 41.25, 42.50
N24 | nocode | S-B14 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：82.3, 89.4, 90.5, 99.2
N25 | nocode | S-B15 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：58.5, 60.6, 62.9, 70.4
N26 | nocode | S-B16 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：72.0975, 73.4072, 73.5120, 75.1297
N27 | nocode | S-B17 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：14.7, 16.4, 21.9, 25.4, 26.5, 37.6, 39.9, 40.6
N28 | nocode | S-C01 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：0.14, 1.24, 3.79, 4.36, 85.35, 89.07
N29 | nocode | S-C02 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：14.89, 15.12, 17.26, 3.12, 3.3, 3.47, 34.02, 38.19, 4.18, 4.47, 4.71, 5.09, 7.44
N30 | nocode | S-C03 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：0.520, 0.555, 0.559, 0.566
N31 | nocode | S-C04 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：0.4, 1.75, 2.82
N32 | nocode | S-C06 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：120.61, 129.14, 148.57
N33 | nocode | S-C07 所引论文表里的数，不是本项目的数；checks.py e3 在存档原文里逐个查过：34.0, 36.5, 37.3, 38.1, 40.1, 48.2, 51.2, 51.6, 52.5, 54.5
```
