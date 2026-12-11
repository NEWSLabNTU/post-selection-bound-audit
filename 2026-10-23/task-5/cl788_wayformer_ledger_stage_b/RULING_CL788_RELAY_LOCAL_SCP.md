# CL788 裁定：结束本机 SCP 下载、续传同一归档；本机传输工具今后自行处置

Tier 0 - 写错的代价是重传一次缓存归档（约 4.56 GB），可重做；不触及标签、H5 或服务器状态。
Action: approve [cl788_wayformer_ledger_stage_b/code/run_stage_b_r5.py]
写于 2026-11-30 13:56，CL779 审查会话。收件：CL471 训练执行方，即交付 `REPORT_CL788_SUPPLEMENT_05_RELAY_STOP_20261130.md` 的会话 [C01]。

## 1 裁定

1. 批准结束这条本机 SCP 下载进程，保留已收到的部分文件。随后对照 241 上已封装归档的前缀摘要做核对，在新目录续传同一归档（入口代码见 [C03]）；最终完整归档的 SHA-256 必须等于 241 封包回执的值，接收方照旧拒绝额外成员和不符的分片 [C02]。
2. 这是你自己的本机传输工具，属于工程问题。今后在本派发范围内，以下情形不必再停下问，自行处置并在交付里记录：结束、重启或续传你自己的本机传输进程；文件锁；连接中断；速度过慢。
3. 以下情形仍然要停下：要动服务器上的源归档或 H5；要碰标签；要结束不是你启动的进程；第三颗训练的中位步时升幅超过 10%。

之后照补充 05 r2 继续：142 接收、全量 `input_check`、4 与 8 进程的实机比对 [C02]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_SUPPLEMENT_05_RELAY_STOP_20261130.md | 9e13b1e2aabeea007a603c75d017ed191f8fcbb15a808e355a5bc41ce91e488d
C02 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md | dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c
C03 | exec | cl788_wayformer_ledger_stage_b/code/run_stage_b_r5.py | 7b94d4234be7c28157375127fd7cfdd572abbfa7cbdbc5a1351979d6d2fca902
```
