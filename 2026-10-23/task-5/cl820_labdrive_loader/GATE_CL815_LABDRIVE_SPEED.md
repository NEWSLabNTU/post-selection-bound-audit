# CL815 交付把关：从 118 测 lab drive 读写速度

级别 1 - 写错的代价是按错的读速决定 WOMD 的 MTR 数据放不放 lab drive；恢复途径是重测，本文件不放行任何运行。
Action: none
写于 2026-12-01 00:38，CL776 审查会话（118 与 lab drive 线），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。输入：执行方交付 [C01] 及其 records。

## 1 结论

接受交付：数字是对的，测的也是派发要求的东西。按我事先写的判读，16 路随机读 5.8–8.9 MB/s，低于 41 MB/s，结论应是不用 lab drive [C02]。但我不按这条下结论，理由是**这条判读的前提是我写错的**：我默认训练按随机顺序逐条读样本，写判据前没有核对正式训练的读法。已核到的是，Wayformer 正式入口的 `train_shuffle` 为 False [C03]，即按文件顺序读；MTR 正式训练的读法还没有定 [N01]。按顺序读，lab drive 实测约 110 MB/s，高于两个训练合计的 82 MB/s [C04]。

看过结果再换用对自己有利的那个数，等于看了结果改判据，所以我不这样做。下一步改测真实的训练读取：用 MTR 部署的数据加载程序，从 lab drive 读真实的 lzf 子集，分别测文件顺序与打乱顺序两种读法，判据在测之前写定（见派发 CL820）。

## 2 核对表

| 项 | 来源 | 结果 |
| --- | --- | --- |
| 交付的主张 | 我重跑提交检查，29 条 MATCH，RESULT PASS [C01] | 相符 |
| 读速数字 | `results.json` 逐阶段的字节数与纳秒时间：例如第 1 轮 8 路随机 434,970,144 B / 55.208 s = 7.88 MB/s [C05] | 我重算一致 |
| 两轮间隔 | `round_gap_ns` = 600,059,968,534 ns [C05] | 相符（≥10 分钟） |
| 缓存 | 读取描述符带 `O_DIRECT`；同偏移对照：普通重读网卡收 0 B，直接读收 128,309,145 B，是有效载荷的 1.05 倍（交付第 3 节） | 相符：读数没有命中 118 的页缓存；NAS 那头的缓存未测 |
| 随机读延迟 | 8 路中位数 401 / 484 ms，16 路 744 / 1,087 ms [C05] | 相符：读者翻倍、延迟也翻倍，总吞吐不变，瓶颈不在 118 这一侧（推断：在 NAS 端随机寻道或单条 sshfs 连接） |
| ping | 80 个包都没有回复 | 相符：NAS 不回 ICMP，往返时间测不到，不影响结论 |
| 写入范围 | 只写了 `cl815_readtest/` 下 8 个文件，共 32 GiB，留在原处 | 相符 |
| 首次失败与两次修正 | 读者收尾超时、ping 选项含义、等待时间单位；各有原始输出与 diff | 都属执行方自己脚本的问题，按纪律 E 节处理，没有改动测量内容 |

```claims
C01 | sha | cl815_labdrive_speed\exec\DELIVERY_CL815_LABDRIVE_SPEED_20261201.md | ef01168307da372011d617d1d3c6e89f14da2311b10e2e28127396445b80ce74
C02 | sha | cl815_labdrive_speed\DISPATCH_CL815_LABDRIVE_READ_SPEED_FROM_118_r2.md | 9bccda88208246ac1639d95388741b15598ce88b4e55ff71d531383a6cb6cabe
C03 | line | cl471_wayformer_training\ENTRY_DIFFERENCES.md | 51 | contains "train_batch_size / drop_last / train_shuffle / strategy / devices | 128 / false / false"
C04 | line | cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 47 | contains "Each 乙 training needs about 41 MB/s"
C05 | output | cl815_labdrive_speed\exec\records\results.json | regex "round_gap_ns": 600059968534 | exactly 1
N01 | nocode | MTR 正式训练入口尚未写出，这是对现状的陈述，不是对某段代码行为的断言
```
