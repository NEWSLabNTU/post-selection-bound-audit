# 把关 CL1089：Wayformer nuPlan 正式拟合终态的回报（CL1019）接受；第 88 至 90 条闭合草稿与记录相符 [C01]

Tier 1 - 判错的代价是三条访问的闭合条目照错的草稿写进访问记录；恢复途径：记录只追加，可再追加更正条目 [N01]。
Action: none

写于 2026-12-13 13:38，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

## 结论

接受 [N01]。三个模式都通过，进程 03:20:13 退出码 0、无首个错误 [C02]。闭合草稿与访问记录、与服务器回执逐项相符，可以照它追加 [N01]。

## 逐项

| 项 | 依据 | 结果 |
|---|---|---|
| 报告与草稿的摘要 | 本机重算 | 与转来的相同 [C01][C03] |
| 执行方回执 | r2 回执末行 | PASS [N01] |
| 三个模式的开始、开表、通过时间 | 服务器读回 7287 的事件行 | 与报告的表、与草稿逐项相同 [C04][C05][C06] |
| D2-B 的参考值是否同一份 | own 模式通过行里的报告摘要 | 是 ea2f7601…，与正式配置第 53 行所绑相同 [C04][C07] |
| 三段预留 | 用草稿里的偏移与长度从访问记录取字节重算 | 三段摘要都与草稿相同 [N01] |
| 每个模式开表一次 | 读回里每个模式一行开表事件 | 成立 [C08] |
| Δ | 三个模式的通过行 | 都是 2.4881979157507845 [C04][C05][C06] |
| 六份共用文件 | 比较回执 | additive 与 loso_mean 两组摘要逐个相同；own 一侧的摘要回执里没有单列，“与 own 相同”是执行方的话，未核 [C09][N01] |

## 未读

`deploy_wait_cl1019_r2.sh`、`preflight_cl1019.sh`、`read_status_cl1019.sh`、两份较早的 SSH 输出 [N01]。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\REPORT_CL1019_WF31_FIT_r2.md | 4baf65a4a2552d7139feed36a0b533ffca2a1b8d7420131f84aed638e21c55eb
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\EXIT.json | 4b70c6fe24163c857c692a909d1f4740b1850935750f06a858939b8e43d16759
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\DRAFT_ACCESS_CLOSEOUT_88_90_CL1019.json | e283b9a8adc99cb39881a743cb657b7f111ae365c8a4421033d9d136af49ba5e
C04 | line | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\SSH_7287_stdout.txt | 14 | contains "2026-12-12T19:21:18.973+08:00 WF31_MODE_PASS own"
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\SSH_7287_stdout.txt | 17 | contains "2026-12-12T23:38:48.049+08:00 WF31_MODE_PASS additive"
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\SSH_7287_stdout.txt | 20 | contains "2026-12-13T03:20:13.007+08:00 WF31_MODE_PASS loso_mean"
C07 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\FORMAL_CONFIG_CL1083_CANDIDATE.json | 53 | contains "ea2f76012f045e62fe194e8752bd6dcdd46e5818719214a9ab9f159d74ba1526"
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\SSH_7287_stdout.txt | 13 | contains "2026-12-12T13:33:55.349+08:00 WF31_ACTUAL_FIT_TABLE_OPEN own"
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\FIT_COMPARISON_RECEIPT.json | 49084c2bf64cbdc5f856e2a308b0df23c65c0d4be2895927037073850afa562d
N01 | nocode | 统筹的把关结论、本机重算的说明与未核说明
```
