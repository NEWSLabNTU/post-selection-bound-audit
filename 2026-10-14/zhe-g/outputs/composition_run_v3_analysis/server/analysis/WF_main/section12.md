### WF · main · 严格匹配子集的描述性开发评估

所有区间均只作描述，以冻结供体库D为条件，不作方向、等效、因果或可部署收益结论。
窗口 192；recordings 25；支持依赖组 25；完整T组 30；正式记录 57800。

|指标|加权|量|单位|点估计|描述性95%自助区间|G_c|G_eff|最大组权重|
|---|---|---|---|---:|---|---:|---:|---:|
|top1|recording|B_real|mm|92.5059|[68.4671, 119.18]|25|25|0.04|
|top1|recording|B_real_relative|relative|0.099386|[0.0763677, 0.128954]|25|21.0964|0.0757396|
|top1|recording|B_donor|mm|92.5642|[68.7483, 118.821]|25|25|0.04|
|top1|recording|B_donor_relative|relative|0.0994486|[0.0767822, 0.128691]|25|21.0964|0.0757396|
|top1|recording|Delta_B|mm|-0.0582437|[-2.68597, 1.98245]|25|25|0.04|
|top1|recording|Delta_B_relative|relative|-6.25755e-05|[-0.00293194, 0.00208793]|25|21.0964|0.0757396|
|top1|recording|rho_donor|ratio|1.00063|[0.979372, 1.03258]|25|16.6429|0.121736|
|top1|recording|baseline|mm|930.774|[770.194, 1087.08]|25|25|0.04|
|top1|window|B_real|mm|96.2259|[70.3493, 122.999]|25|19.1402|0.09375|
|top1|window|B_real_relative|relative|0.0999501|[0.0775369, 0.128332]|25|15.3024|0.128724|
|top1|window|B_donor|mm|95.9988|[70.9461, 121.853]|25|19.1402|0.09375|
|top1|window|B_donor_relative|relative|0.0997142|[0.0781033, 0.127701]|25|15.3024|0.128724|
|top1|window|Delta_B|mm|0.227054|[-2.1185, 2.26729]|25|19.1402|0.09375|
|top1|window|Delta_B_relative|relative|0.000235841|[-0.00223609, 0.00228835]|25|15.3024|0.128724|
|top1|window|rho_donor|ratio|0.99764|[0.978115, 1.02487]|25|12.8521|0.14381|
|top1|window|baseline|mm|962.739|[789.651, 1120.22]|25|19.1402|0.09375|
|minADE6|recording|B_real|mm|58.7022|[44.2837, 73.0055]|25|25|0.04|
|minADE6|recording|B_real_relative|relative|0.135624|[0.104693, 0.169406]|25|20.8585|0.0902983|
|minADE6|recording|B_donor|mm|58.8982|[44.7326, 72.8552]|25|25|0.04|
|minADE6|recording|B_donor_relative|relative|0.136077|[0.105594, 0.169317]|25|20.8585|0.0902983|
|minADE6|recording|Delta_B|mm|-0.196014|[-2.59852, 1.50676]|25|25|0.04|
|minADE6|recording|Delta_B_relative|relative|-0.000452866|[-0.0061307, 0.00340962]|25|20.8585|0.0902983|
|minADE6|recording|rho_donor|ratio|1.00334|[0.974571, 1.04825]|25|17.9394|0.087345|
|minADE6|recording|baseline|mm|432.829|[358.562, 510.835]|25|25|0.04|
|minADE6|window|B_real|mm|64.3701|[45.7091, 81.0963]|25|19.1402|0.09375|
|minADE6|window|B_real_relative|relative|0.147872|[0.105896, 0.187694]|25|16.9064|0.111497|
|minADE6|window|B_donor|mm|64.1558|[45.9163, 80.3667]|25|19.1402|0.09375|
|minADE6|window|B_donor_relative|relative|0.14738|[0.106243, 0.186362]|25|16.9064|0.111497|
|minADE6|window|Delta_B|mm|0.214241|[-1.72995, 1.74054]|25|19.1402|0.09375|
|minADE6|window|Delta_B_relative|relative|0.000492159|[-0.00401186, 0.00393672]|25|16.9064|0.111497|
|minADE6|window|rho_donor|ratio|0.996672|[0.973279, 1.03004]|25|11.2861|0.165946|
|minADE6|window|baseline|mm|435.309|[369.379, 498.304]|25|19.1402|0.09375|

固定M、G1、城市、原截断程度、换出名次和原换入十分位全部列于 cells.csv；单次分布及正部/P90差列于 M1.csv。线性化t区间和recording重抽敏感性逐格并列；不得将区间位置表述为确认性判断。

来源剔除分两种预算并列：main 保持原 M（不足预算的窗口排除并计数）；main_recompute 在剩余动作上按同一规则 M=min(64,n) 重算（两侧同 M，窗口基本保留）。G1_remaining是在变化后的集合上取max，单独标明。距离趋势只作描述；未发现趋势不排除残余失配。

每个目标依赖组只含一个 recording：recording 重抽与依赖组重抽是同一设计的两次独立蒙特卡洛重复，不是另一种敏感性。

与完整H候选的同预算headroom比较不在本脚本内（定义见注册修订）；没有Q2兑现证据。
