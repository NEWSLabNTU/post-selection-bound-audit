# 补充 CL1017-22：a0004 换配置照你的建议做；08 训完后 241 GPU1 与各卡空档接 MTR WOMD 06 的 0.1 m 噪声 [C01]

Tier 1 - 判错的代价是卡继续空着，或噪声段重叠、漏段；恢复途径：按段收据合并，缺段可补，不读标签，不碰主线账本 [N01]。
Action: run [C02]

写于 2026-12-12 13:20，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP17_TRIGGERS_RECORD_20261212.md` 的会话（「MTR WOMD（241）」）[C01]。

## 0 统筹的错

两台卡上午空了几个小时，241 GPU1 在 08 训完后也没有排好接手的活。这两处都是统筹没排卡时间线造成的，不是你的错 [N01]。

## 1 a0003 换 a0004：照你的建议马上做

- 加入 a0004 的训练配置，更新 STAGED.json，旧文件改名保留，触发和代码都不改 [N01]。
- 只认尝试名、路径、续跑来源这三类差异。出现别的差异，或种子、数据、模型、精度、评估参数有任何不同，就停下报告 [N01]。
- 用第 39 轮副本在 CPU 上预检，通过才算换好 [N01]。
- 第 40 轮出来时还没换好：换好后把同一个触发重新起一次，只起一次 [N01]。
- 139 盘：08 正式账本先跑。同时把 139 上的噪声段转到 NAS，逐个文件核 sha256。证书 A 段等剩余空间够了再起。本地副本先不删，删除要负责人另批 [N01]。

## 2 噪声：06 的 0.1 m 接在 08 主线后面

依据是负责人 12-11 19:27 的话：噪声不删，排在主线之后，先跑 0.1 m [C03]。

**先后：**
1. 08 的正式账本和证书在 139、133 上照原安排跑，噪声不抢 [N01]。
2. 06 的主线（正式账本与证书）有没跑完的，先跑完 [N01]。
3. 06 的 0.1 m 噪声。段计划、入口、收据格式都照 07 [C04]，由空出来的卡领段，不重叠、不漏段 [N01]。
4. 08 的 0.1 m 噪声排在 06 之后 [N01]。

**241 GPU1：** 08 训完、终态检查点照补充 04 存好两份之后 [C05]，在 241 上起一个服务器端触发（tmux），接 06 的 0.1 m 噪声段。
- 起噪声前，先在 241 GPU1 上用同样的 32 窗做一次零幅核对 [C06]，和 06 正式账本逐位比。全部相同才起；有不同就不在 241 上跑噪声，报给我 [N01]。
- 241 与 133、139 软件栈是否相同未核，零幅核对就是检查这一点 [N01]。
- 段写完就转到 NAS；起新段前核 241 可用空间，够一段的实测大小才起 [N01]。
- **让位：** Wayformer nuPlan 第一轮拟合放行后，241 GPU1 要给它用。到时我会在派发里写明，届时 241 GPU1 不再起新段，正在跑的段跑完就停 [N01]。

## 3 不变

不读标签，不打分，不跑大幅度曲线，不碰别人的进程 [N01]。

## 4 回报

一次回报写清：
- 换好 a0004 的时间、差异清单、预检结果；
- 两台起跑的时间；
- 241 触发挂好的时间、零幅核对结果；
- 06 主线还缺什么；
- 每张卡接下来 24 小时的预计时间线，空档要写出来 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP17_TRIGGERS_RECORD_20261212.md | b85feabf3febe12c386699161df90f1d4db0f33858c207e1e9508eac2d37ead9
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\noise_launch_133_r4.sh | 0475cbc651c4ae47c904dc50b22a86ffc502611a8dab7e4bf352a111056bf981
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C04 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_14_MTR_139_NOISE.md | 694f0aa63d5cc824e4fb0e8d8d851547df458e31b98256c445fd55e923366f99
C05 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_04_MTR08_TERMINAL_COPIES.md | 027114fb8768c074a2645c0f30d2bf7c38a5f0ea6cf0a8b6b092bc02471a1b8f
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\zero_launch_133_r1.sh | 71232a47279e07020c7ee4ca98a189c0841300efc03b99c933e6f8e5d8b53c45
N01 | nocode | 统筹对 a0004 换配置、241 GPU1 与噪声先后的安排
```
