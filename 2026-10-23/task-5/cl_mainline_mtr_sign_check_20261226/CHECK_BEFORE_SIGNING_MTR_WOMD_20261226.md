# 签字前的核对：MTR WOMD 更正件与放行件候选第四版

Tier 3 - 若这里判错，负责人会在一份与盘上文件不符的更正件上签字；首读批示之前都能改正 [N01]。
Action: none
写于 2026-12-26 01:03，主线总表（二）（Claude 对话）。负责人的话：检查没问题就签 [C01]。本件是核对记录，不是签字，也不是首读批示 [N01]。

## 一　结论

- 更正件可以签：下表六项都相符 [N02]。
- 首读批示等起 06 之前那一趟交付、我判过以后再下。那一趟还在真账本上调造的真值，没有交付 [C06][N03]。

## 二　核对表

| # | 核什么 | 怎么核 | 结果 | 出处 |
|---|---|---|---|---|
| 1 | 更正件在盘上的摘要 | 设备上算 | 与候选第四版里填的科学锁摘要相同 | [C02][C03][N02] |
| 2 | 更正件第一节钉的十个件 | 脚本从盘上逐个算摘要 | 十个都相同 | [C02][N02] |
| 3 | 程序清单的 81 个文件 | 脚本逐个比盘上的文件 | 81 个都相同，没有缺的 | [C04][N02] |
| 4 | 候选第四版的程序一栏对程序清单 | 脚本逐键比 | 81 项的键与摘要都相同 | [C03][C04][N02] |
| 5 | 候选第四版对第三版 | 脚本摊平后逐键比 | 236 个键里两处不同，就是科学锁的路径和摘要 | [C03][C05][N02] |
| 6 | 候选里还空着的格 | 脚本列出 | 四格：批示的路径与摘要、放行期的起与止；由首读批示来填 | [C03][N02] |

## 三　起 06 之前那一趟的现状（还没有判）

- 执行方的记录：真账本上第一批两组不合格；改了轴，第二批取了第 2 组 [C06]。
- 这是在调造的真值，不碰标签 [N03]。
- 交付到了我看四样：试过的各组是不是都报了；次序是不是先写下、后看结果；钉的程序有没有动；两份补充记录写成没有 [N03]。
- 这一趟若查出程序要改，程序清单就要换版，更正件得再出一份更正。所以更正件现在签，代价至多是再签一次，标签不受影响 [N03]。

## 四　签字的话

- 建议负责人回一句：**“我签 MTR WOMD 更正件，第三节那一句和第七节各句照建议写。”** [N04]
- 首读批示另下，那时写明候选的摘要和放行期起止 [C02][N04]。

## 五　没有核的

- 241 上签字夹里那一份更正件的字节，由执行方放上去以后自己核 [N05]。
- 更正件第十节列的各项，照旧没有核 [C02][N05]。
- 起 06 之前那一趟的结果 [N05]。

```claims
C01 | line | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | 5 | contains "如果检查没问题的话我就签字"
C02 | sha | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json | 73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\PROGRAMS_MTR_WOMD_20261225_r3.json | 43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\RELEASE_CANDIDATE_MTR_WOMD_20261225_r3.json | 14d7a8a1205fe107f8030ab36d5098f79d81af36c197a8405bc165cdfc316250
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\records\DESIGN_ORDER_2.txt | 2 | contains "两组都不合格"
N01 | nocode | 本件的定级与性质
N02 | nocode | 本轮在设备上用脚本做的比对：十个钉的件、程序清单 81 项、候选第四版的程序一栏、候选第三版与第四版逐键
N03 | nocode | 对起 06 之前那一趟现状的读法与到货后的看点
N04 | nocode | 建议的签字用语与批示的次序
N05 | nocode | 没有核的各项
```
