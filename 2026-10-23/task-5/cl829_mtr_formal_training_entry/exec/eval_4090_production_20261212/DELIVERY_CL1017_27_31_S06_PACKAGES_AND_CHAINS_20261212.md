# CL1017-27、-31 交付：06 账本与噪声两份放行包，Top-1 读数，118 两卡自动接续已挂起 [C01][C02]

Tier 1 - 判错的代价是 06 的账本或噪声白跑、或卡空着；恢复途径：都不读标签，改了重跑即可，118 上放一个 STOP 文件就能停下接续。
Action: none

写于 2026-12-12 16:17，CL829 MTR nuPlan 执行会话。收件：科研（7）。接着 06 放行申请 [C03] 和原因续报 [C04]。

## 1 请您做的

**在放行件里写上要放行的作业文件摘要。** 放行件到了，我把它放上 118，写到的作业就自动开始，没写的不会动 [C05]。账本和噪声可以分两次放行 [N01]。

| 06 的账本 | 卡 | 作业文件摘要 |
|---|---|---|
| 06 正式账本 | GPU1 | `5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06` [C31] |
| 06 证书账本 | GPU1 | `357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed` [C32] |
| 06 证书账本 | GPU0，K4 过了才用 | `d0829b3d9ba70315efff91db5df0423eb0c6072195442d6c2217d41a67187d64` [C33] |

| 06 的噪声 | 卡 | 作业文件摘要 |
|---|---|---|
| N2 零幅（V 核对） | GPU1 | `f5e6a72198b27bc54787821ecbb8650948e761e5aab92ffa3bb2719df61999dc` [C34] |
| N2 零幅（V 核对） | GPU0 | `0ca9a9dd123da246d419a0e7080b292682261e6b4496e0dac7379d345c6f7209` [C35] |
| N1 零幅（R 核对，N1b 共用） | GPU1 | `033925b05a221474a246cdf409d729093e5e5707777a5c29e56c7f509c636c5a` [C36] |
| N1 零幅（R 核对，N1b 共用） | GPU0 | `a1f14978f2fe0492e59b183ad1e0142602ce29cf8dec49037cb139e21260ba80` [C37] |
| N2 0.1 m | GPU1 | `9ffc3d5cad20e04afd5d2602f48302d9e90fc882f5d1140e88ea791785563bf7` [C38] |
| N2 0.1 m | GPU0 | `5f56d72ddab8b1a6c288f7f3aeaf48f13bb48536081da9ad68c7aa4e93e5222e` [C39] |
| N1 0.1 m | GPU1 | `4412011e404a11268aebb59b26d23af21dc774f48e20540507213d4703de9eb5` [C40] |
| N1 0.1 m | GPU0 | `13e5b9e7ff41bd9c99d088b181824b7507f39379bb2c7d82ad24eaef739483fd` [C41] |
| N1b 0.1 m | GPU1 | `822199e598d32239c187645f50e41d9b3e6fc925ec1a971cda0215768de0bbd2` [C42] |
| N1b 0.1 m | GPU0 | `111c60b393b71e44b058a4941faa18b7633bdef4d030da5fa1c86a13f177a7f3` [C43] |
| N2 0.01 m | GPU1 | `029a3bc597a668ec4e10f1e0a155450c4ae0e5af2f3c8566393a3ac38396a9db` [C44] |
| N2 0.01 m | GPU0 | `57100a5b2b48192f45aafca7e59c7bcbe1ca8fe90e267f68f6b4396b0b3ad66f` [C45] |

每份账本只会跑一次，两张卡的作业文件是二选一 [C06]。

**有三处是我定的，您不同意就说：**
1. **K4 不过时，噪声改在 GPU1 上跑，不上 GPU0。** 您在补充 31 里写的是 GPU0 直接跳到噪声 [C02]。但噪声的零幅核对要求与正式账本逐位相同 [C07]，正式账本是 GPU1 跑的。K4 不过就说明两张卡逐位不同，在 GPU0 上跑，这项核对多半过不了 [N01]。
2. **噪声共六份账本：** 两份零幅核对、三份 0.1 m，再加 N2 的 0.01 m。登记的重测读法第一步要比较 0.01 m 和 0.1 m [C08]，您给 NDPNet 定的也是两档都做 [C09]。
3. **GPU1 空下来时也接噪声，** 不只 GPU0 [N01]。

## 2 Top-1 读数（补充 27 第 1 节第 2 项）

用已存的账本在 CPU 上算，Top-1 轨迹前 30 帧 [C10]：

| 组 | 动作数 | 超 0.1 mm | 超 1 mm | 最大 |
|---|---|---|---|---|
| K5 打乱批内次序 [C11] | 18,832 | 0 | 0 | 0.031 mm |
| K6a 批 128 对 64 [C12] | 18,832 | 2 | 0 | 0.584 mm |
| K6b 批 128 对 1 [C13] | 18,832 | 3 | 0 | 0.588 mm |
| K7 原始输入，单独对批内 [C14] | 2,915 | 0 | 0 | 0.032 mm |

**登记读数用的那条轨迹，没有一个动作超过 1 mm。** 超线都落在别的候选轨迹上 [C11][C12][C13][C14]。K7 的双精度判别也跑完了，四组都是五条全过 [C15]。

## 3 118 上现在挂着什么

三条线在 tmux 里，16:16 挂起，不靠我的电脑 [C16]：
- **GPU1：** 在等 06 正式账本的放行件 [C17]。放行件到、卡连续两次读数为空，就自己开始 [C05]。
- **GPU0：** 在等 DenseTNT 08 的训完回执 [C18]。只看“卡空了”不够，训练重启时也会空一下 [N01]。回执到后跑 K4，用原程序原作业 [N01]。按它每轮约 1.7 小时推算，约 12-13 01:30 [N01]。
- **CPU：** 已核过双精度记录，四组全过 [C19]。之后负责每份账本的整份读回和两项零幅核对 [N01]。

**之后的次序：** 正式账本先跑。K4 那时已过，证书账本就上 GPU0 并行；没到或没过，就接着在 GPU1 上跑 [C06]。噪声要等正式账本读回通过；0.1 m 的要等零幅核对通过 [C20]。零幅核对不过就停下报您 [N01]。

## 4 用时与空间（按 32 窗实测速度外推）

- 正式账本约 2.2 小时，证书账本约 10.8 小时 [C03]。
- 噪声六份共约 1,514 万行，约 11 小时，约 265 GB [N01]。lab drive 还有 17,513 GB [C21]。

## 5 演练与验收

- 接续程序在 118 上用替身演练，26/26 [C22]。您点名的三种都在内：判别不过不起、没有放行件不起、卡没空只等 [C23]。
- 读回与零幅核对用已有的 32 窗账本测，18/18 [C24]。放行件放置工具 8/8 [C25]。
- 验收计划 [C26]，运行前已记下摘要 [N01]。接续程序 [C27]，队列 [C28]，整包的文件清单 [C29]。
- **演练时补上的一处缺口：** 06 放行申请里的启动办法，没有先建 lab drive 上的输出上级目录，照那样启动会立刻停下。现在已经建好 [N01]。放行后用这里的接续程序启动，不再用那份申请里的启动工具 [N01]。

## 6 还没有的

- **07、08 不在这个队列里。** 它们的作业要写进检查点摘要，得等训练结束；进生产前各自还要先过 K5 到 K8 [C30]。我会在它们训完前写好并演练 [N01]。
- 大幅度噪声（0.3、1、3 m）没有排 [N01]。

SUPERSEDED-OK prod_certificate_s06.json 同名加 _gpu0 的是另一张卡的变体，不是替代件 [N01]

```claims
C01 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_27_MTR_NUPLAN_PROD_PACKAGE_AND_118_CHAINS.md | 2cdeca67e382528df2d84cd8a5532b3e6f4166de1aee54e25bd0d6b86b5999be
C02 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_31_118GPU0_AFTER_K4.md | 7744d4580ddcfd6c58a6d45f1d01dd6d12c182cf9b5acd606721956960ee5fde
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\DELIVERY_CL1017_21_S06_LEDGER_RELEASE_REQUEST_20261212.md | 440ec3a1e4fbf5127d9706ae3fe1fbf12cdb9a270dea4d0fee948cd6b7475cf8
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_21_PACKING_CAUSE_20261212.md | 58fb42acc5df6f1a496ce5d83901cbd7b41c647b29e4102f92b6105e9ce9c0e4
C05 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_01 | regex ^PASS (without a release only K4 runs and the lanes wait \|a release of the two ledgers starts these two and no noise .+\|another process on a card: wait; .+)$ | exactly 3
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_01 | regex ^PASS (K4 passes early: .+\|K4 late: .+\|one differing action fails K4: .+\|every ledger has one claim .+)$ | exactly 4
C07 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 20 | contains "每个动作与正式账本同键的动作逐位一致"
C08 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 96 | contains "每颗种子 R(0.01 m) 的点值 ≥ R(0.1 m) 的点值"
C09 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_33_NDP_NOISE_ARMS_AND_START.md | 19 | contains "即 N2:0.01 与 N2:0.1，都要做"
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\top1_gap.py | f08e0d197af12bcc7c15649537c78da030792837e617a65798ae0cde5e08fff8
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_top1_r1 | regex ^TOP1 .+"name": "K5", "top1_above_0\.1mm": 0, "top1_above_1mm": 0, .+"top1_max_mm": 0\.0305.+$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_top1_r1 | regex ^TOP1 .+"name": "K6a", "top1_above_0\.1mm": 2, "top1_above_1mm": 0, .+"top1_max_mm": 0\.5838.+$ | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_top1_r1 | regex ^TOP1 .+"name": "K6b", "top1_above_0\.1mm": 3, "top1_above_1mm": 0, .+"top1_max_mm": 0\.5876.+$ | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_top1_r1 | regex ^TOP1 .+"name": "K7_alone_vs_(first\|last)", "top1_above_0\.1mm": 0, "top1_above_1mm": 0, .+"top1_max_mm": 0\.0324.+$ | exactly 2
C15 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^VERDICT cause established: single-precision rounding, amplified by map selection$ | exactly 4
C16 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_arm_01 | regex ^mtr06_(cpu\|gpu0\|gpu1): 1 windows \(created Sat Dec 12 16:16:05 2026\)$ | exactly 3
C17 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_arm_01 | regex ^.+"formal_s06": "no release file".+$ | exactly 1
C18 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_arm_01 | regex ^.+completion receipt: FileNotFoundError.+"task": "k4_two_cards".+$ | exactly 1
C19 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_arm_01 | regex ^.+"event": "DONE", "ok": true, "problems": \[\],.+"task": "double_precision".+$ | exactly 1
C20 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_01 | regex ^PASS (noise starts after the read-back .+\|a failed read-back of the formal ledger stops all noise.+\|gate V fails: .+\|gate R fails: .+)$ | exactly 4
C21 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_deploy_final | regex ^17513G$ | exactly 1
C22 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_01 | regex ^CHAIN_REHEARSAL PASS 26/26$ | exactly 1
C23 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_01 | regex ^PASS (a failed double precision line: .+\|without a release only K4 runs .+\|another process on a card: wait; .+)$ | exactly 3
C24 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_01 | regex ^CPU_TOOLS PASS 18/18$ | exactly 1
C25 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\records\test_place_release_01.txt | regex ^PLACE_RELEASE PASS 8/8$ | exactly 1
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\ACCEPTANCE_PLAN_CHAIN_118.md | a65f7d9a2d3abe04f46c61b23b544ae45f25e5a323d9e93903c1b01c095c8df5
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\tools\chain118.py | 0790f00528131c4411e2f18bf6c09cbdf0f5a898d6b76c962432540f598fdd15
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\QUEUE_S06.json | 32d35eb679bafaa134e1c526cb68bd40a228c100eb5088998bb89c492577d9b0
C29 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_deploy_final | regex ^a7320e423ab4d7ed1cf79995f6a0674baefce36537e218c8d8e525698d787258  SHA256SUMS$ | exactly 1
C30 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 20 | contains "07、08 进生产前各自再跑 K5 到 K8"
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_formal_s06.json | 5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_certificate_s06.json | 357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_certificate_s06_gpu0.json | d0829b3d9ba70315efff91db5df0423eb0c6072195442d6c2217d41a67187d64
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_noise_n2_zero_s06_gpu1.json | f5e6a72198b27bc54787821ecbb8650948e761e5aab92ffa3bb2719df61999dc
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_noise_n2_zero_s06_gpu0.json | 0ca9a9dd123da246d419a0e7080b292682261e6b4496e0dac7379d345c6f7209
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_noise_n1_zero_s06_gpu1.json | 033925b05a221474a246cdf409d729093e5e5707777a5c29e56c7f509c636c5a
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_noise_n1_zero_s06_gpu0.json | a1f14978f2fe0492e59b183ad1e0142602ce29cf8dec49037cb139e21260ba80
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_noise_n2_01m_s06_gpu1.json | 9ffc3d5cad20e04afd5d2602f48302d9e90fc882f5d1140e88ea791785563bf7
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_noise_n2_01m_s06_gpu0.json | 5f56d72ddab8b1a6c288f7f3aeaf48f13bb48536081da9ad68c7aa4e93e5222e
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_noise_n1_01m_s06_gpu1.json | 4412011e404a11268aebb59b26d23af21dc774f48e20540507213d4703de9eb5
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_noise_n1_01m_s06_gpu0.json | 13e5b9e7ff41bd9c99d088b181824b7507f39379bb2c7d82ad24eaef739483fd
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_noise_n1b_01m_s06_gpu1.json | 822199e598d32239c187645f50e41d9b3e6fc925ec1a971cda0215768de0bbd2
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_noise_n1b_01m_s06_gpu0.json | 111c60b393b71e44b058a4941faa18b7633bdef4d030da5fa1c86a13f177a7f3
C44 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_noise_n2_001m_s06_gpu1.json | 029a3bc597a668ec4e10f1e0a155450c4ae0e5af2f3c8566393a3ac38396a9db
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r1\jobs\prod_noise_n2_001m_s06_gpu0.json | 57100a5b2b48192f45aafca7e59c7bcbe1ca8fe90e267f68f6b4396b0b3ad66f
N01 | nocode | executor's own statement of design choices, estimates from the measured speeds, and what is not done
```
