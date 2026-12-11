### WF · swap · 严格匹配子集的描述性开发评估

所有区间均只作描述，以冻结供体库D为条件，不作方向、等效、因果或可部署收益结论。
窗口 196；recordings 25；支持依赖组 25；完整T组 28；正式记录 54308。

|指标|加权|量|单位|点估计|描述性95%自助区间|G_c|G_eff|最大组权重|
|---|---|---|---|---:|---|---:|---:|---:|
|top1|recording|B_real|mm|139.702|[86.656, 211.265]|25|25|0.04|
|top1|recording|B_real_relative|relative|0.140788|[0.0902703, 0.209351]|25|19.0532|0.120799|
|top1|recording|B_donor|mm|139.951|[86.6588, 211.614]|25|25|0.04|
|top1|recording|B_donor_relative|relative|0.141038|[0.0906514, 0.209175]|25|19.0532|0.120799|
|top1|recording|Delta_B|mm|-0.248684|[-3.11084, 2.49954]|25|25|0.04|
|top1|recording|Delta_B_relative|relative|-0.000250617|[-0.00284361, 0.00265638]|25|19.0532|0.120799|
|top1|recording|rho_donor|ratio|1.00178|[0.980578, 1.02409]|25|10.7894|0.224307|
|top1|recording|baseline|mm|992.288|[796.593, 1229.73]|25|25|0.04|
|top1|window|B_real|mm|141.95|[89.4684, 221.156]|25|18.9802|0.0969388|
|top1|window|B_real_relative|relative|0.16095|[0.106122, 0.232235]|25|19.4253|0.0832807|
|top1|window|B_donor|mm|141.719|[88.9959, 220.419]|25|18.9802|0.0969388|
|top1|window|B_donor_relative|relative|0.160689|[0.104989, 0.232371]|25|19.4253|0.0832807|
|top1|window|Delta_B|mm|0.230459|[-2.14203, 2.81652]|25|18.9802|0.0969388|
|top1|window|Delta_B_relative|relative|0.000261307|[-0.00237145, 0.00316092]|25|19.4253|0.0832807|
|top1|window|rho_donor|ratio|0.998376|[0.976807, 1.01577]|25|9.72356|0.253418|
|top1|window|baseline|mm|881.946|[739.726, 1067.29]|25|18.9802|0.0969388|
|minADE6|recording|B_real|mm|77.1001|[57.2572, 97.4041]|25|25|0.04|
|minADE6|recording|B_real_relative|relative|0.168295|[0.118762, 0.231194]|25|18.5678|0.105124|
|minADE6|recording|B_donor|mm|77.951|[57.8904, 98.3259]|25|25|0.04|
|minADE6|recording|B_donor_relative|relative|0.170152|[0.120324, 0.232867]|25|18.5678|0.105124|
|minADE6|recording|Delta_B|mm|-0.850934|[-2.80532, 0.812867]|25|25|0.04|
|minADE6|recording|Delta_B_relative|relative|-0.00185743|[-0.00604876, 0.00185238]|25|18.5678|0.105124|
|minADE6|recording|rho_donor|ratio|1.01104|[0.988796, 1.0377]|25|17.4577|0.088112|
|minADE6|recording|baseline|mm|458.125|[358.124, 571.377]|25|25|0.04|
|minADE6|window|B_real|mm|77.5965|[58.4862, 99.4632]|25|18.9802|0.0969388|
|minADE6|window|B_real_relative|relative|0.190695|[0.138899, 0.255355]|25|18.7551|0.0835714|
|minADE6|window|B_donor|mm|77.5774|[58.5076, 99.6632]|25|18.9802|0.0969388|
|minADE6|window|B_donor_relative|relative|0.190648|[0.138745, 0.255043]|25|18.7551|0.0835714|
|minADE6|window|Delta_B|mm|0.019136|[-1.49772, 1.19345]|25|18.9802|0.0969388|
|minADE6|window|Delta_B_relative|relative|4.70272e-05|[-0.0036047, 0.00302608]|25|18.7551|0.0835714|
|minADE6|window|rho_donor|ratio|0.999753|[0.983801, 1.01988]|25|15.019|0.147879|
|minADE6|window|baseline|mm|406.915|[341.84, 491.278]|25|18.9802|0.0969388|

固定M、G1、城市、原截断程度、换出名次和原换入十分位全部列于 cells.csv；单次分布及正部/P90差列于 M1.csv。线性化t区间和recording重抽敏感性逐格并列；不得将区间位置表述为确认性判断。

来源剔除分两种预算并列：main 保持原 M（不足预算的窗口排除并计数）；main_recompute 在剩余动作上按同一规则 M=min(64,n) 重算（两侧同 M，窗口基本保留）。G1_remaining是在变化后的集合上取max，单独标明。距离趋势只作描述；未发现趋势不排除残余失配。

每个目标依赖组只含一个 recording：recording 重抽与依赖组重抽是同一设计的两次独立蒙特卡洛重复，不是另一种敏感性。

与完整H候选的同预算headroom比较不在本脚本内（定义见注册修订）；没有Q2兑现证据。
