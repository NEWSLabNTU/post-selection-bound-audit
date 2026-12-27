# 补充 CL1073：CL1072 之后的一步，试 NDPNet 在 243 上能不能逐位重现（一个窗，不重起噪声） [C01]

Tier 1 - 判错的代价是对补救办法估错，后面重写主账本或改判据的建议立在错的读数上；恢复途径：试探不读标签，产物都在新目录，可以重做 [N01]。
Action: run [C02]

写于 2026-12-13 11:37，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：243 的 Codex NDPNet 线，即写出 `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1072_ZERO_V_P1_P3_r2.md` 的会话 [C03]。
发出本件即为批准第 2 节；派发 CL1072 r2 的其余部分照旧，其中「不加确定性开关去试」一句由本件取代 [C01][N01]。

## 0 到现在的读数和我的判断

- 你的 P1、P3 我收下：失败段 962 行与原账本的坐标字节全部不同，各类动作都有，最大 1.56e-6 m，首选序号 0 行改变 [C03][C04]。表我对着 #7267 的原始输出核过 [C04]。
- 你随后口头报的统计（经主聊天转来，没有文件，我没有核）：失败段 N1 零幅 899 行的预测字节有 899 种，坐标字节 899 种，分数字节 36 种，首选序号 1 种 [N01]。请把这组读数连同出处写进下一份报告 [N01]。
- 入口里 N1 的每一行用同一份名单，零幅时位移为零 [C05]；每次送进模型的是单独一个图组成的批 [C06]。所以这 899 行的输入相同、批的构成也相同，输出却各不相同 [N01]。批内位置或批大小的解释与代码不符 [C06]。
- 我的判断：同一进程里相同输入的输出不逐位相同，来源在建图或前向里。这是甲 [N01]。P2 照做照报，但它不再是决定性的一步 [N01]。

## 1 要的性质

| 性质 | 它回答什么 | 这一项查不出问题的情形 |
|---|---|---|
| Q1 同一窗、同一名单的图连建两次，图里各张量的字节是否相同（CPU，不过模型） | 不同来自建图还是前向 | 只比形状不比字节 |
| Q2 打开框架的确定性设置后，同一进程里 N1 零幅 899 行的预测字节有几种 | 确定性设置能不能消掉进程内的差 | 只跑一行 |
| Q3 同样设置下两个进程各跑一次，逐行互比 | 能不能跨进程重现 | 两次共用输出目录 |
| Q4 确定性设置下是否有算子报错或告警，是哪一个；这一个窗的用时与不开设置时之比 | 重写主账本是否可行、要多少卡时 | 吞掉告警 |
| Q5 确定性设置下的输出与原 06 账本的差（分类表，同 P1 的口径） | 量级有没有变 | 只报是否相同 |

验收计划照常由你写，摘要在第一次运行之前记下；Q2、Q3 的计数脚本先在本机用合成库跑通，反例是改一个分数字节后种数加一 [C07]。

## 2 你要做

1. 入口文件的字节不改 [C02]。确定性设置放在一个新的外层脚本里，由它先设好再调入口；外层脚本的路径和摘要写进报告 [N01]。用哪些设置由你定，逐项列出 [N01]。
2. 窗、种子、检查点、输入、各支、环境变量与失败段那次相同 [C08]。输出写到 `/home/thsxw/ndpnet_noise_CL1017_33_a01/diag_cl1073/` 下的新目录，不得已存在 [N01]。
3. 每次起之前读一次 GPU0：空闲不足 6,380 MiB 就等，不算故障 [C09]。串行，不并行 [N01]。
4. Q1 在 CPU 上做，`CUDA_VISIBLE_DEVICES` 置空 [N01]。

不做的事 [N01]：不重起噪声；不经过等待程序；不碰 `STARTED`、后备等待程序、08 账本进程、别人的进程；不改核对程序和配置；不读标签；不删任何东西；不重写任何主账本。

## 3 停下来报的情形

- 确定性设置下入口直接报错退出：报是哪个算子、报错原文；不换别的办法绕过去 [N01]。
- Q2 的种数仍大于 1：报种数，Q3 照做 [N01]。
- 我第 0 节的理由若有文件或读数与它矛盾 [N01]。

## 4 你要报的

1. Q1 到 Q5 的读数和原始输出的出处；外层脚本与各设置 [N01]。
2. P2 的结果，若还没报 [N01]。
3. 原账本入口与现在的噪声入口在前向这一步有没有不同（同一函数、同一批法），给行号 [N01]。
4. 07、08 正式账本当时的入口和起止时刻，用来估重写的卡时 [N01]。

Q1、Q2 出来就先报 [N01]。报告过门时只因标注被拒，属工程问题：补标注、重过门、留下被拒回执并列出改动行；MISMATCH 仍然停 [N01]。检查纪律 `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C10]。

## 5 我读了什么

- 全文：你的 P1、P3 报告，#7267 的原始输出 [C03][C04]。
- 部分：入口里排各支动作的函数、NDPNet 的前向函数、主循环里取每一行的一段 [C05][C06]。
- 没有读：你的比较脚本、验收计划、#6618、#6620；建图函数所在的 `womd_data.py` 不在本机 [N01]。243 我没有连 [N01]。

```access
READ   | pc  | T5\cl1073_supp_cl1072_determinism_probe
READ   | pc  | T5\cl1072_dispatch_ndp_noise_243_zero_v_diagnosis
READ   | pc  | T5\cl1031_ndp_noise_wait_limit
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
WRITE  | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
READ   | 243 | /home/thsxw/ndpnet_noise_CL1017_33_a01
WRITE  | 243 | /home/thsxw/ndpnet_noise_CL1017_33_a01/diag_cl1072
WRITE  | 243 | /home/thsxw/ndpnet_noise_CL1017_33_a01/diag_cl1073
```

SUPERSEDED-OK ssh_log.py 本线 243 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体
SUPERSEDED-OK REPORT_CL1072_ZERO_V_P1_P3_r2.md 这是该报告的最新一版

```claims
C01 | sha | T5\cl1072_dispatch_ndp_noise_243_zero_v_diagnosis\DISPATCH_CL1072_NDP_NOISE_243_ZERO_V_DIAGNOSIS_r2.md | caaf6c492606f3292c7c7e39ffaf188bb7c4078568b97c9bc242ccf8163d648c
C02 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\n0_ledger_r3_cl1017_33_candidate.py | 2104c2ad220ba3a43d172c8810939c160b9cb9f7125742f9b56b46f4b1ae15c1
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1072_ZERO_V_P1_P3_r2.md | 4453941a3be50bea355065ea80e4ddb5a420a5d137a7e9158c1ebdeb2c27abfa
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7267_10.4.42.243\stdout.txt | 5d89e3616a0feeee20854995263af599b6d173da53166148bcde37fc42d95982
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\n0_ledger_r3_cl1017_33_candidate.py | 120 | contains "base, None, None, {base[o]: displacement(rng, amplitude)}"
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\n0_ledger_r3_cl1017_33_candidate.py | 322 | contains "self.Batch.from_data_list([graph])"
C07 | plan | CL1073.Q2-one-score-byte
C08 | sha | T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json | 5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242
C09 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 302 | contains "free-reserved>=model_peak+margin"
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的判断、要求、停止条件与阅读说明
```
