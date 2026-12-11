# C 修正与 WF 新危险 development 采集：完成报告

本轮完成 C 修正验收、D 完整 metadata 准备，以及服务器48329上的真实 frozen-WF GPU gain 采集。A/B 旧结果保留，未重训 selector/risk/motion，未新增 feature、loss、veto threshold。confirmation 三个预留 recordings 未打开。

**阶段结论：确实补到了新危险监督，但4个危险scene只能归为2个操作性episode、2个recordings，未达到5个新episode资源节点；不能据此声称危险监督已充分，或已经解决风险泛化。**

## 完成量与技术排除

| 项目 | 数量 |
|---|---:|
| 全库仅文件名库存 DB / parent recordings | 1381 / 142 |
| development 中完成 metadata 枚举的原生 DB shards / recordings | 78 / 12 |
| margin-eligible tagged candidates（metadata） | 195890 |
| outcome-blind 时间间隔/旧窗口排除后的冻结新窗口队列 | 453 |
| 原生 SDK 未返回精确 token | 126 |
| WF 原生候选数 N<19 | 263 |
| 可评估新 scenes | 64 |
| 其中 N=19、无合法swap的结构性no-op scenes | 4 |
| 新 selected-dangerous scenes | 4 |
| 去重后的已闭合操作性episode / recordings | 2 / 2 |
| 可评估场景的全部合法 actions / 已查询 actions | 27759 / 10371 |

453窗口全部原样保留，不补选、不静默更换场景。389项是原生SDK/预算资格排除，未出现可用WF输入因为SF前端而被额外剔除的情况。未查询的17388个action gain保留NaN+mask，不当作0。这里只筛完预先冻结的453窗口队列，**不是筛完nuPlan-val全部195890候选scene**。停止原因是冻结队列用尽，非达成5个episode。

## 新危险 cases

| Scene token | Recording | 命中policies / 15 | 最负D (m) | D/J0 |
|---|---|---:|---:|---:|
| 0996849fad14527d__0 | 2021.08.09.17.55.59_veh-28 | 3 | -0.529937 | -1.294 |
| f8ba93070999545d__0 | 2021.06.07.18.53.26_veh-26 | 2 | -0.541927 | -7.915 |
| ec6ad6e39d1c5d60__0 | 2021.06.07.18.53.26_veh-26 | 1 | -0.641246 | -0.504 |
| 7a65c24e89255161__0 | 2021.06.07.18.53.26_veh-26 | 12 | -2.755052 | -1.674 |

任一预注册B policy实际Top-1满足D<−0.5m即可进入候选集；15个policy/seed重复不当成独立scene。三个veh-26窗口按预注册≤60s连接规则归为同一episode；这是可观察的prediction-ADE-harm episode，不是GT驾驶安全事件或独立性证明。新cases不纳入旧C诊断、不影响其checkpoint/参考库。

## GPU、复现与验收

- 实际使用RTX4090 / PyTorch2.7.1+cu118 / CUDA11.8，WF在cuda:0上eval且参数冻结；TF32关闭。GPU_OBSERVATION保留实际CUDA进程、显存和利用率；GPU只在gain阶段工作。
- 回放6个原先缓存case：184D完全一致，最高score差1.1921e−7，6/6动作与no-op决定一致。motion/B输入严格使用observable whitelist，future GT只在ADE求值中使用。
- 所有执行Top-1主标签使用singleton forward。no-op/native预测、重复forward、membership置换后原生排序、same-K均通过；singleton与batch的最大J差1.9784e−6m，两个forward值均留存。
- 15个B权重、5个paired motion80 donor、checkpoint selection与12个新recordings隔离；不是重新训练的cross-fit，称为source-unseen frozen teacher。
- 最终验收核验1713个数组文件及原始DB/maps/teacher/source fingerprints；源码注册、修正receipt和历史源码保留。

## 描述性U（开发采集队列，不能作自然分布性能确认）

64个场景每个先平均15policy，再按scene等权：mean U=-25.986mm；双侧各10% trimmed mean=-11.879mm（每侧floor(0.1N)个scene）；worst5%=-438.804mm（ceil(0.05N)个scene）。

catastrophic命中4/64 scenes（任一policy）；18/960 policy-scene observations，或18/890 executed policy actions。三个分母严格分开；重复policy不作为独立统计样本。未给自然分布CI或将采集数据解释成性能confirmation。

## 实现检查与修正记录

1. 新服务器缺原dev_acquisition模块：在新场景读取前失败；补回与原plan SHA一致的依赖。
2. CPU辅助模块导入清空CUDA_VISIBLE_DEVICES：GPU入口可用性断言在任何gain生成前拦截；恢复隔离GPU进程的device0。保留前后注册和源码，不重算既有标签。
3. N=K结构性no-op不得依赖SF前端成功，且全失败batch必须先审计原因：在label之前登记工程修正。最后3项的零通过保护触发，检查为两项原生SDK过滤、一项N=2；用原frontend/screen处理并原样提交，科学停止规则、队列和hyperparameters没有变化。
4. 交付打包的ZipFile参数调用错误仅影响打包，已修正；未影响模型、数组或标签。

## C与后续边界

C修正结果见上级wf_risk_cd_v2/C修正结果.md：5208记录、46模型上下文、query-only recording exclusion和独立feature-collision审计通过；原A/B保留。输入/hidden邻域证据仍只支持case-study，不能单独证明representation failure。

本轮仅完成新监督采集。尚未启动下一轮risk训练，不能声称risk模型效果改善。若继续比较数据增量，应另行冻结old-only / 等规模outcome-blind new-data / enriched new-data对照，以及scene/recording权重、严格nested donor/B/risk隔离；64场景的未知action不能当safe。confirmation继续封存。

复核文件：PROTOCOL.md、REGISTRATION.json、results/final_audit.json、results/dangerous_scenes.csv、results/complete.json。交付包含代码、metadata、native inputs、5fold184D、15policy scores、masked gains、sanity与GPU日志；大体积rawDB/maps不打包，但保留逐文件来源/哈希。

补充严格置换验收：对全部64个可评估scene，固定audit RNG=1729随机打乱完整候选tensor及其token映射，再恢复原生排序，检查baseline与第一预注册policy的选择。全部预测逐位相同（max difference=0），未更改任何label/score/权重。记录见results/random_candidate_order_audit.json。

主缓存包已逐文件验证4335个成员及注册科学源码哈希；补充报告与严格随机置换验收单独交付，不修改主缓存包。