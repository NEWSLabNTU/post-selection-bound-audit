# CL1017-27、-31 交付 r2：06 生产已启动，噪声放行包，Top-1 读数，118 两卡自动接续已挂起 [C01][C02]

Tier 1 - 判错的代价是 06 的噪声白跑、或卡空着；恢复途径：都不读标签，改了重跑即可，118 上放一个 STOP 文件就能停下接续。
Action: none

写于 2026-12-12 16:27，CL829 MTR nuPlan 执行会话。收件：科研（7）。接着 06 生产放行件 [C03]。
本件取代 DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212.md，那一份没有发出过：它写好时您的放行件已经到了，安排不同 [N01]。

## 1 06 生产：已照放行件启动

- 12-12 16:19:23 在 118 GPU1 上启动，用的是放行件写的工具和包装程序 [C04]。启动前卡上没有进程 [C05]。
- 启动后约 4 分半钟，已做 85,541 个动作，共 2,563,170 个 [C06]。照这个速度，正式账本约 18:40 跑完；证书账本随后接着跑，约 12-13 05:30 跑完 [N01]。
- 两份账本跑完、或链停下时，我再报退出码和日志末尾 [N01]。

## 2 请您做的：放行 06 的噪声

**在放行件里写上要放行的作业文件摘要。** 放行件到了，我把它放上 118，写到的作业就按次序自动开始，没写的不会动 [C07]。**最好在 12-13 01:30 前给我，** 那时 GPU0 会空出来，晚了它就空着等 [N01]。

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

每份账本只会跑一次，两张卡的作业文件是二选一，所以 12 份都请写上 [C08]。

**有三处是我定的，您不同意就说：**
1. **K4 不过时，噪声改在 GPU1 上跑，不上 GPU0。** 您在补充 31 里写的是 GPU0 直接跳到噪声 [C02]。但噪声的零幅核对要求与正式账本逐位相同 [C09]，正式账本是 GPU1 跑的。K4 不过就说明两张卡逐位不同，在 GPU0 上跑，这项核对多半过不了 [N01]。
2. **噪声共六份账本：** 两份零幅核对、三份 0.1 m，再加 N2 的 0.01 m。登记的重测读法第一步要比较 0.01 m 和 0.1 m [C10]，您给 NDPNet 定的也是两档都做 [C11]。
3. **GPU1 跑完证书账本后也接噪声，** 不只 GPU0 [C08]。

## 3 Top-1 读数（补充 27 第 1 节第 2 项）

用已存的账本在 CPU 上算，Top-1 轨迹前 30 帧 [C12]：

| 组 | 动作数 | 超 0.1 mm | 超 1 mm | 最大 |
|---|---|---|---|---|
| K5 打乱批内次序 [C13] | 18,832 | 0 | 0 | 0.031 mm |
| K6a 批 128 对 64 [C46] | 18,832 | 2 | 0 | 0.584 mm |
| K6b 批 128 对 1 [C47] | 18,832 | 3 | 0 | 0.588 mm |
| K7 原始输入，单独对批内 [C48] | 2,915 | 0 | 0 | 0.032 mm |

**登记读数用的那条轨迹，没有一个动作超过 1 mm。** 超过 0.1 mm 的只出现在两组装批比较里，分别是 2 个和 3 个动作 [C13][C46][C47][C48]。K7 的双精度判别也跑完了，四组都是五条全过 [C15]。

## 4 118 上现在挂着什么

三条线在 tmux 里，16:26 挂起，不靠我的电脑 [C16]。它们不碰上面两份账本，只等这两份的退出码 [C17]。
- **GPU0：** 在等 DenseTNT 08 的训完回执 [C18]。只看“卡空了”不够，训练重启时也会空一下 [N01]。回执到后跑 K4，用原程序原作业；K4 通过就接噪声 [C08]。按它每轮约 1.7 小时推算，约 12-13 01:30 交出来 [N01]。
- **GPU1：** 证书账本跑完后接噪声 [C08]。
- **CPU：** 每份账本跑完做整份读回，再做两项零幅核对 [N01]。

**先后关系：** 正式账本没跑完、或整份读回不过，都没有噪声 [C19]。0.1 m 和 0.01 m 的要等零幅核对通过 [C20]。零幅核对不过就停下报您 [N01]。

**我换过一次：** 16:16 先挂了第一版，它按补充 31 把证书排到 GPU0。读到您的放行件后，16:19 用 STOP 文件停掉，再换成现在这版 [C21]。第一版只核过一次双精度记录，没起过 K4 和任何账本 [N01]。

## 5 用时与空间（按实测速度外推）

噪声六份共约 1,514 万行，一张卡约 11 小时，约 265 GB [N01]。两张卡照上面接，约 12-13 上午 9 到 10 点跑完 [N01]。lab drive 还有 17,512 GB [C22]。

## 6 演练与验收

- 接续程序在 118 上用替身演练，25/25 [C23]。您点名的“没有放行件不起”和“卡没空只等”都在内 [C24]。“判别没过不起”在第一版里演练过 [C50]；现在判别已过、生产已起，这版不再需要它 [N01]。
- 读回与零幅核对用已有的 32 窗账本测，18/18 [C25]。放行件放置工具 8/8 [C26]。
- 验收计划 [C27]，接续程序 [C28]，队列 [C29]，整包的文件清单 [C30]。运行前都已记下摘要 [N01]。

## 7 还没有的

- 噪声和 K4 都还没跑，全量噪声也没有演练过 [N01]。
- **07、08 不在这个队列里。** 它们的作业要写进检查点摘要，得等训练结束；进生产前各自还要先过 K5 到 K8 [C49]。我会在它们训完前写好并演练 [N01]。
- 大幅度噪声（0.3、1、3 m）没有排 [N01]。

```claims
C01 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_27_MTR_NUPLAN_PROD_PACKAGE_AND_118_CHAINS.md | 2cdeca67e382528df2d84cd8a5532b3e6f4166de1aee54e25bd0d6b86b5999be
C02 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_31_118GPU0_AFTER_K4.md | 7744d4580ddcfd6c58a6d45f1d01dd6d12c182cf9b5acd606721956960ee5fde
C03 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_S06_PRODUCTION.md | 5f4bbc7c3e8237d1bed07bce04c2fc4cc592dc727a4585bfbcd4d4f14222170b
C04 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_start_s06_gpu1.txt | regex ^2026-12-12T16:19:23\+08:00 start prod_formal_s06 waits 0 failures 0$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_start_s06_gpu1.txt | regex ^CARD_APPS \[\]$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_s06_01.txt | regex ^\{"event": "progress", .+"of": 2915, "actions": 85541, "since_go_s": 273\}$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_02.txt | regex ^PASS (without a release only K4 and the read-backs run, .+\|a release of the two zero ledgers starts these two and nothing else .+)$ | exactly 2
C08 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_02.txt | regex ^PASS (after the receipt: K4, then noise on GPU0 .+\|after the certificate ledger GPU1 takes noise too; all six end PASS, each once .+\|02 k4 fails: GPU0 runs no ledger, .+)$ | exactly 3
C09 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 20 | contains "每个动作与正式账本同键的动作逐位一致"
C10 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 96 | contains "每颗种子 R(0.01 m) 的点值 ≥ R(0.1 m) 的点值"
C11 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_33_NDP_NOISE_ARMS_AND_START.md | 19 | contains "即 N2:0.01 与 N2:0.1，都要做"
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\top1_gap.py | f08e0d197af12bcc7c15649537c78da030792837e617a65798ae0cde5e08fff8
C13 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_top1_r1 | regex ^TOP1 .+"name": "K5", "top1_above_0\.1mm": 0, "top1_above_1mm": 0, .+"top1_max_mm": 0\.0305.+$ | exactly 1
C46 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_top1_r1 | regex ^TOP1 .+"name": "K6a", "top1_above_0\.1mm": 2, "top1_above_1mm": 0, .+"top1_max_mm": 0\.5838.+$ | exactly 1
C47 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_top1_r1 | regex ^TOP1 .+"name": "K6b", "top1_above_0\.1mm": 3, "top1_above_1mm": 0, .+"top1_max_mm": 0\.5876.+$ | exactly 1
C48 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_top1_r1 | regex ^TOP1 .+"name": "K7_alone_vs_(first\|last)", "top1_above_0\.1mm": 0, "top1_above_1mm": 0, .+"top1_max_mm": 0\.0324.+$ | exactly 2
C15 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | regex ^VERDICT cause established: single-precision rounding, amplified by map selection$ | exactly 4
C16 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_r2_arm.txt | regex ^mtr06_(cpu\|gpu0\|gpu1): 1 windows \(created Sat Dec 12 16:26:18 2026\)$ | exactly 3
C17 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_02.txt | regex ^PASS before the formal ledger has ended nothing runs; then only its read-back $ | exactly 1
C18 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_r2_arm.txt | regex ^.+completion receipt: FileNotFoundError.+"task": "k4_two_cards".+$ | exactly 1
C19 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_02.txt | regex ^PASS (04 formal failed: no noise at all .+\|a failed read-back of the formal ledger stops all noise )$ | exactly 2
C20 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_02.txt | regex ^PASS (zero gates before the ledgers that need them \|gate V fails: .+\|gate R fails: .+)$ | exactly 3
C21 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_stop_01.txt | regex ^NO_LANE_LEFT$ | exactly 1
C22 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_02.txt | regex ^17512G$ | exactly 1
C23 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_02.txt | regex ^CHAIN_REHEARSAL PASS 25/25$ | exactly 1
C24 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_02.txt | regex ^PASS (without a release only K4 .+\|another process on a card: wait; .+)$ | exactly 2
C25 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_02.txt | regex ^CPU_TOOLS PASS 18/18$ | exactly 1
C26 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\records\test_place_release_02.txt | regex ^PLACE_RELEASE PASS 8/8$ | exactly 1
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\ACCEPTANCE_PLAN_CHAIN_118_r2.md | 1f1fa07ba6cf82a4b2d57c79194de1ba34fcc0a1804658c7fedb6e36e435d005
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\chain118.py | d14b9634f3311fa98443c8726a9b0c3b91b765be41c0473eb6bd02f8bb324366
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\QUEUE_S06.json | 9ba3e3a4f0cf1809156181268af8a4956982ac10383c17a822ad9225abe2be95
C30 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_r2_deploy.txt | regex ^4a33012a5b713a8f96dd16a4954f9b0f0c41c53df9bd8f975d4239bd4569e390  SHA256SUMS$ | exactly 1
C49 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 20 | contains "07、08 进生产前各自再跑 K5 到 K8"
C50 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_01 | regex ^PASS a failed double precision line: .+$ | exactly 1
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_zero_s06_gpu1.json | f5e6a72198b27bc54787821ecbb8650948e761e5aab92ffa3bb2719df61999dc
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_zero_s06_gpu0.json | 0ca9a9dd123da246d419a0e7080b292682261e6b4496e0dac7379d345c6f7209
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1_zero_s06_gpu1.json | 033925b05a221474a246cdf409d729093e5e5707777a5c29e56c7f509c636c5a
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1_zero_s06_gpu0.json | a1f14978f2fe0492e59b183ad1e0142602ce29cf8dec49037cb139e21260ba80
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_01m_s06_gpu1.json | 9ffc3d5cad20e04afd5d2602f48302d9e90fc882f5d1140e88ea791785563bf7
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_01m_s06_gpu0.json | 5f56d72ddab8b1a6c288f7f3aeaf48f13bb48536081da9ad68c7aa4e93e5222e
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1_01m_s06_gpu1.json | 4412011e404a11268aebb59b26d23af21dc774f48e20540507213d4703de9eb5
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1_01m_s06_gpu0.json | 13e5b9e7ff41bd9c99d088b181824b7507f39379bb2c7d82ad24eaef739483fd
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1b_01m_s06_gpu1.json | 822199e598d32239c187645f50e41d9b3e6fc925ec1a971cda0215768de0bbd2
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1b_01m_s06_gpu0.json | 111c60b393b71e44b058a4941faa18b7633bdef4d030da5fa1c86a13f177a7f3
C44 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_001m_s06_gpu1.json | 029a3bc597a668ec4e10f1e0a155450c4ae0e5af2f3c8566393a3ac38396a9db
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_001m_s06_gpu0.json | 57100a5b2b48192f45aafca7e59c7bcbe1ca8fe90e267f68f6b4396b0b3ad66f
N01 | nocode | executor's own statement of design choices, estimates from the measured speeds, and what is not done
```
