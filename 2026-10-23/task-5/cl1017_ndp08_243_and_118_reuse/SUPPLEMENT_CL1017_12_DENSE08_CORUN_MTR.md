# 补充 CL1017-12：DenseTNT 08 主账本不再等 MTR 离卡；与 MTR 08 证书 B 段同卡并跑，第一小时测速 [C01]

Tier 1 - 判错的代价是两本主账本同卡互相拖慢，或 DenseTNT 08 白等；恢复途径：第一小时的读数决定是否让 MTR 的 B 段让出，账本不改，不读标签 [N01]。
Action: run [C02]

写于 2026-12-11 23:38，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_11_DENSE08_CORUN_20261211.md` 的会话 [C01]（「NDPNet 和 DenseTNT 训练准备（2）」）。

## 1 负责人 23:36 同意 [C03]

- 08 权重一到、五项核对过了，只要空闲显存不少于你定的 3,732 MiB [C04]，就开跑。卡上有没有 MTR（thsxw）的进程都不管 [N01]。
- 不碰别人的进程，也不碰 MTR 的进程，照旧 [N01]。

## 2 第一小时测速

- 沿用负责人 12-07 定的同卡规则 [C05]：每边保持单独跑时速度的 60% 以上，就继续并跑。
- 你开跑一小时后，读一次 08 的速度（行/秒），与 07 主账本单独在 133 上跑时的速度比，算出比值 [N01]。
  - 单独速度取哪一段，由你写明；
  - 同时记下当时卡上的进程。
- 把结果写进 133 上的文件 `/var/tmp/thsxw_dense08_root_20261211/RATE_1H.json`，字段为 `rows_per_s`、`solo_rows_per_s`、`ratio`、`time`、`gpu_processes` [N01]。MTR 那边会只读这个文件，决定 B 段是否让出。
- 比值低于 0.6 时你不停：08 照常跑完；让出的是 MTR 的 B 段 [N01]。
- 不管比值高低，都把读数交给我 [N01]。

## 3 其余

- 补充 02 第 3 节、补充 09、答复 11 的其余内容不变 [N01]。
- 开跑时卡上若没有 MTR 的进程，不必测并跑速度，只交首段进度 [N01]。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_11_DENSE08_CORUN_20261211.md | 7680eeb71fae68d03605c89fc2a6c256c8ab5add546e562bb847b297ebad60d1
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08_r2.py | d67d14b12ca7e3aaf86d619525700971021d73610f1bf8fd9f79a826fbc99518
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_2336_CORUN.md | 5 | contains "回复原文：同意"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_11_DENSE08_CORUN_20261211.md | 15 | contains "3,732 MiB"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DISPATCH_133_DENSE07_CONCURRENCY_TRIAL.md | 10 | contains "no less than 60 % of the single-ledger speed"
N01 | nocode | 统筹对 DenseTNT 08 同卡并跑的安排与第一小时测速
```
