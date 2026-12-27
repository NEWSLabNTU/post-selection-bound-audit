# 负责人消息原文（2026-12-22，台北时间约 21:30 到 21:45 之间，贴入科研（11）会话；我 21:46 开始照它改核收程序）

科研（11）照原文保存，只作出处，不加改动。本件取代 ORDER_OWNER_RECEIPT_T1_20261222.md：那份标题把到达时刻误写为约 21:57，正文相同。

---

总报第 3 版（dc95bb6d…）和 receive5.py（b11cd40f…）核收。S5 一结束就用它收，不用再等我。
一、批准只读这三处，改动只写在 T5\cl1329_keyan11\ 下：
T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\
T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_t1_pc\
T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_ndp_origin\
T1 照放行件和补充件继续做。
二、还缺两处，S5 跑完前改好：
1. 内容核收 receipt_pc.py 仍绑旧包 b6dfe63e…，还要 20 个退出码。改成 p01 的包、授权件和三路收尾结果。107 行、24 个故障、各项对照的核法不变。
2. T1 入口 bind_pc.py 的 MATCH 仍是旧号 a01-r3 的身份，要换成 p01。
两处各配一个反例：把旧包的身份放进去，必须拒收。
三、DenseTNT 那条线归分出来的会话，你不碰。NDPNet 首读用同一份字段清单，不另写。
