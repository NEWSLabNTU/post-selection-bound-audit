# CL417 接受终态回报与 A/B 准备
Tier 1 - 本地准备可以修订；错误放行会消耗正式运行身份。
Action: read-only

接受 r2 的 W4 双字段与退出观测，关闭交接中“核 v2 终态”待办 [C01]。终态另记 disturbed=true、others_policy=continue_disclose、affected_epochs 涉及 epoch 1 与轮间或轮外；把原记录带入 v2/v3 审计，不从这些字段推断数值影响，不作废也不评分 v2 [C02]。保留逐轮比较要求。CL574 静默计时按 r2 所述适用时点。生产 HOLD。

执行方下一项为本地准备 A/B 演练方案。依据 v5r3 候选交付和原 WALK，先列可抵扣的同字节证据，再列剩余性质、成功和失败用例、候选及入口身份、一次尝试起点、隔离目录、停止及回执丢失处置、时间和空间预算。明确如何保证与真实卡门、分离 job、初始化及首次前向顺序一致，并避免占用正式身份或读取正式真值。可用既有本地非保护证据。资料不足的条目单列。交方案和输入清单给统筹复审，此轮不连服务器、不占 GPU、不安装或写授权。C 留到 M_Y 独立节点。
```claims
C01 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/REPORT_CL417_V2_TERMINAL_READONLY_r2.md | 2bbbe3efbc93ba039d233e1f34c019efa6d1999ff9f07ab8179863bf29f13a94
C02 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/records/terminal.json | 0105fc461562d03a95837f71df551b4d76f235924e429ae989ec363c40e96ebd
```