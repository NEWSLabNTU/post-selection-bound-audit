# CL417 第二对四项用途合并签认 r2

Tier 3 - 四项用途分别消耗一次受限开发集授权，恢复沿用既有规则。
Action: none

待签认。请以本件和同附的 241 r2 字节原件替换旧签认版本。旧授权对应的四个用途键均未消费，r2 的批准目标尚未启用。[C01][C02][C03][C06]

## 新旧差异

- H5 由 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5` 绑定至已验收的目标副本 `/home/thsxw/cl829_evo_relocated_20261202/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`。设备号从 66308 改为 2065，inode 从 77207597 改为 44183531，ctime 随迁移更新。目标副本摘要采用迁移验收实算结果，文件长度与 mtime 一致。[C01][C02][C04]
- A1 改为挂载迁移后的同一场景集，795 个登记成员均与迁移清单的摘要对应。A1 仍是 40 条匹配录制、795 窗，所读原始 pickle 含未来数据。A2 与正式评分的 H5 字段仍为 center_gt_trajs 和 center_gt_trajs_mask。[C01][C02][C05]
- 241 保留旧操作和关闭回执。接续使用独立操作目录与版本化第二对挂载，同一个登记根和四个用途键。候选授权引用和身份接入回执随登记更新，原 B128 账本、P4 和正式身份原件继续作为来源。两臂共卡披露沿用原件。[C01][C02][C03][C06]

## 一次签认四项

| 训练臂 | 用途 | 接续操作 ID |
|---|---|---|
| M_X | F3 联合 A1/A2 | `cl417-second-m_x-f3-20261008-r2` [C01][C05] |
| M_Y | F3 联合 A1/A2 | `cl417-second-m_y-f3-20261008-r2` [C01][C05] |
| M_X | 正式评分 | `cl417-second-m_x-scoring-20261008-r2` [C01][C05] |
| M_Y | 正式评分 | `cl417-second-m_y-scoring-20261008-r2` [C01][C05] |

两臂均沿用种子 20261008、预留原生身份和 epoch 100 末轮件。模型、删表、配方、窗口、字段范围、用途键与科学判据沿用原签认。四份新登记、操作及签认目标的 SHA-256 见 r2 原件。[C01][C02][C05]

签认后从 M_X F3 接续，再运行 M_Y F3。两臂均通过后才逐臂评分、持久化、T6、同臂对账、封存，并在写入者关闭后完成既定 P6 最终复核。[C01]

## 原始证据索引

- r2 四项签认原件，含登记、操作、用途键、完整现场挂载、复用证据和预计输出路径。`cl417_exposure_retraining/second_pair_20261008/CL417_SECOND_PAIR_SIGNING_INPUTS_241_r2.json` [C01]
- 原签认版本及原候选和四份绑定。`cl417_exposure_retraining/second_pair_20261008/CL417_SECOND_PAIR_SIGNING_INPUTS_241.json` [C02]
- 原 M_X F3 停止及四项用途未消费。`cl131_post_seed2_tools/phase_b/ssh_log/5720_10.4.42.241/stdout.txt` [C03]
- 迁移清单的 H5 目标副本摘要及失败关闭证据。`cl131_post_seed2_tools/phase_b/ssh_log/5723_10.4.42.241/stdout.txt` [C04]
- r2 落位和四项登记与操作摘要。`cl131_post_seed2_tools/phase_b/ssh_log/5725_10.4.42.241/stdout.txt` [C05]
- r2 逐字节取回及签认状态。`cl131_post_seed2_tools/phase_b/ssh_log/5726_10.4.42.241/stdout.txt` [C06]

```claims
C01 | sha | cl417_exposure_retraining/second_pair_20261008/CL417_SECOND_PAIR_SIGNING_INPUTS_241_r2.json | b84eaa4266aa8f02bc71a93a02b9008567d24da8cf13f2d8bf9b726168b9d6e2
C02 | sha | cl417_exposure_retraining/second_pair_20261008/CL417_SECOND_PAIR_SIGNING_INPUTS_241.json | 2e4263a36dd39f5eac44562d830c0a016120a6c488501dbd36332582add49c15
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5720_10.4.42.241/stdout.txt | c819152bcc9cae9530259bde19b347f20a4ea5c66c9c7ddd82a1a679005f37cf
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5723_10.4.42.241/stdout.txt | 13963b5e8ace0e0f881f69623bc72bfdc0b1c30ed938eb69cc567bdd10a3315e
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5725_10.4.42.241/stdout.txt | 6e2745ef65bc4617e15e7444995b538e294fc1b6b2173b40f505d73da9f7fba3
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5726_10.4.42.241/stdout.txt | 3362bcae2101bc36fc2aeaeb089a3cda4354676ceadea21a23f5a1138dd38661
```
