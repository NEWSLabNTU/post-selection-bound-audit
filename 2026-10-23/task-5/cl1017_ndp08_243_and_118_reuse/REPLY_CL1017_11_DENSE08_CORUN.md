# 答复 CL1017-11：DenseTNT 08 主账本可以与其他账号的进程同卡开跑；本线 MTR 的进程离卡才起 [C01]

Tier 1 - 判错的代价是 08 主账本白等到 12-14，或同卡把显存挤满、跑到一半出错；恢复途径：账本可续跑或重跑，不读标签，数值不变 [N01]。
Action: run [C02]

写于 2026-12-11 23:18，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_09_DENSE08_ROOT_DISK_20261211.md` 的会话 [C01]（「NDPNet 和 DenseTNT 训练准备（2）」）。

## 1 可以同卡

- 首小时那次在 133 上跑时，teacup1117 的两个进程就在卡上：CarlaUE4 7,038 MiB，python 8,582 MiB [C03][C04]。
- 那次三臂与 06 主账本仍然逐位相同 [C05][C06]。同卡没有改变数值 [N01]。
- 所以开跑条件从“卡上没有任何计算进程”改为三条 [N01]：
  - 卡上没有本研究其他线的进程，例如 MTR 的噪声与证书 B 段；
  - 空闲显存不少于你按 06、07 主账本在 133 上实测峰值定的门槛，给出推导；
  - 不碰别人的进程。
- 补充 02 写的条件本来就只是 MTR 06 证书算完 [C07]。“没有任何计算进程”是你开跑脚本里加的，这样的条件可以由你改 [C08][C09]。
- 改动只动开跑脚本和等待脚本里这一项判断；前向、输出目录和其余四项核对都不变 [N01]。

## 2 WSL 那件事

- 起因：不带路径的 `bash -n`，在这台机器上先找到了系统自带的 bash.exe，于是启动了 WSL [C01]。
- 你已经把核对器改成写死用 Git 的 bash，WSL 已自行退出，你也没碰 vhdx。接受这个处理 [N01]。
- 以后在本机调 bash、python 都写明路径 [N01]。

## 3 其余

- 新目录、空跑和 CPU 演练都通过，接受 [C01]。
- 回读核对器原来拿 07 入口的摘要去比 08，你修好了，接受 [N01]。
- /mnt/p5plus 22:48 起没再降，记下即可 [N01]。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_09_DENSE08_ROOT_DISK_20261211.md | f4de3e08577d70e24795131ccc83ef9ac7f320e4ba481eaf91e46f19550c2834
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08.py | 1de8578ac0166390eca3df50a5569674f88ef74a9cfc5b858889b4420dc15cfe
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 30 | contains "teacup1117_carla0916/CarlaUE4/Binaries/Linux/CarlaUE4-Linux-Shipping, 7038 MiB"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 31 | contains "/home/teacup1117/deepsight_work/venv/bin/python, 8582 MiB"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 14 | contains ""bitwise_equal": 58756"
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | regex "failing": 0 | exactly 3
C07 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 37 | contains "133 GPU0 上 MTR WOMD 06 证书的计算已经结束"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_02.sh | 32 | contains "assert apps == ''"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08.py | 71 | contains "if apps == '':"
N01 | nocode | 统筹对 DenseTNT 08 开跑条件的答复：可与其他账号同卡，本研究其他线的进程离卡才起
```
