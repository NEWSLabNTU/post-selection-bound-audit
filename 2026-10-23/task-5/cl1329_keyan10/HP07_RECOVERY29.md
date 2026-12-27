# HP07-a02 故障对账与最小恢复范围
Tier 3 - 跨号重开会增加实际访问次数。保留原证，未经决定不执行。
Action: none
Kind: supplement

台北 2026-12-19，CL635，v6。#9845 核实三颗预记。#9852 在原域按原计划核验 H 账，START 一次，24,104 对 CONSUME 和 OK，顺序和摘要链错误零，账内 STOP 和 CLOSED 均零。外层另有 stop，客端退出 80，外层退出 1，无三颗 CPU 总收口、无权重租约。保留全部计次，不能补开原号或补签成功。[C01][C02][C03][C04][C05]

最后一项 OK 到 stop 文件约 1.34 秒。OK 记录在逐件核验及关闭后，随后仍有组合解码、投影、派生和回执核对。dispatch 先建三颗后顺收，早期子端失败可延迟发现。workers 把异常合并为 81，父端清理未保留等待状态，entry 把后段异常合并为 80。原证不足以唯一还原首个异常行，也未证明任何一颗数值不符。[C02][C03][C04]

原端回收子进程，原投影仅驻内存。计次链不含恢复所需的数组、系数、历史菜单或逐窗轨迹。不能复用散列、系统页缓存或空卡代替同次核验。不重读只能保留原账并停止，三颗权重原有次数未使用。[C02][C03][C04][C06]

## 一次合并裁定 [C05][C06][C07]

1. 保留 a01 和 a02 全部原锁及失败证据，按失败结账，不补成功。仅给后继 HP07-a03 新订单、新根、一次重新定位挂载与逐项预记。允许原保管端再读同一 15 项 H 的 24,104 个成员各至多一次，三号合计各至多两次。仅在同次三颗 CPU 全过后，按原条件自动接续全菜单配对，三权重跨号合计各至多一次。[C03][C05][C06]
2. 接受旧号首个异常未能唯一还原的风险。限加原域固定故障阶段、源码行、异常类及等待状态，禁止输出值或异常正文。差异独审及无实件核验完成，重核 241 空卡、有效额度、连续排程、共性故障和并发，沿用已准计次、受理和隔离条件，原互斥转接至新号关闭。如不续按失败交还。无新科学用途、无评估或 Q6，异常即锁，禁止自动重试。[C04][C06][C07][C08]

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9845_10.4.42.241\stdout.txt | 4cb0d2e7509218ffef4f8d72fca790a938b279cd38538a83380c92f52797a8af
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9851_10.4.42.241\stdout.txt | 64e26aac0d9ade02301c441d3758284d0d36bbab819b8ffcc1fcdcacaaab2e43
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9852_10.4.42.241\stdout.txt | 15c0e421f59143e79c404468cd646ceea4c6b7dfa6f12e5b48176a09aaf2aaf4
C04 | sha | T5\cl1329_keyan10\a02\hp29\bound24_r2.zip | f7ec26220805edc514cfed96fe5c11e042a7d7b7c6d1472700921c315107e202
C05 | sha | T5\cl1329_keyan10\HP07_LOCK29_r2.md | 3b3e9ef18872d5a1a6007800f0e6ec310ba06e0998d675428cbaa7359a5297ab
C06 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C07 | sha | T5\cl_mainline_next_keyan11_k6_20261219\NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md | a37a19c0a767d20ebefab6e5ebf34862bab4ac6448df31c419393342886562ea
C08 | sha | T5\cl1329_hp_origin\a02\cpu_fault_location.patch | cea297c6d791377daabdd77c10b13d732b23677ff9d7befc225d852a35eec0df
```
