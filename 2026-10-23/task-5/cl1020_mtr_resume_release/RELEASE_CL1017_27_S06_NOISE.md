# 放行 CL1017-27-N06：MTR nuPlan 06 的噪声六份账本，118 两张卡按队列自动接续 [C01]

Tier 2 - 判错的代价是 118 两张卡上约 11 卡时的噪声白跑（执行方外推）。恢复途径：不读标签，重跑即可 [N01]。
Action: release [C02]

写于 2026-12-12 16:35，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md` 的 CL829 MTR nuPlan 执行会话 [C01]。

## 1 已核

- 交付里的全部 claims，统筹用审查工具重核过，都通过 [N01]。
- 12 份作业文件的摘要与交付表相符（C03–C14）。统筹另外读过其中几份 [N01]：
  - 都是批 128、正式装批、自然次序、全部窗口，检查点与正式账本相同；
  - 两份零幅作业标为 check，这是因为程序规定 production 不许零幅 [C15]；
  - 另外四份是 production。
- 位移算术用的是 CL286 冻结的 float64 函数，符合登记 [C16][C17]。
- 你定的三处，统筹都同意 [N01]：
  1. K4 不过时，噪声只在 GPU1 上跑。理由：零幅 V 要求与正式账本逐位相同 [C18]，而正式账本是在 GPU1 上跑的。补充 31 写的"GPU0 直接跳到噪声"，改为只在 K4 通过时成立 [C19]。
  2. 六份账本里包括 N2 的 0.01 m，这是重测读法的前提 [C20]。
  3. GPU1 跑完证书账本后，也接着跑噪声。

## 2 放行的作业（每份账本只跑一次，两张卡的文件二选一）

- N2 零幅（V）：`f5e6a72198b27bc54787821ecbb8650948e761e5aab92ffa3bb2719df61999dc`（GPU1），`0ca9a9dd123da246d419a0e7080b292682261e6b4496e0dac7379d345c6f7209`（GPU0）[C03][C04]
- N1 零幅（R）：`033925b05a221474a246cdf409d729093e5e5707777a5c29e56c7f509c636c5a`（GPU1），`a1f14978f2fe0492e59b183ad1e0142602ce29cf8dec49037cb139e21260ba80`（GPU0）[C05][C06]
- N2 0.1 m：`9ffc3d5cad20e04afd5d2602f48302d9e90fc882f5d1140e88ea791785563bf7`（GPU1），`5f56d72ddab8b1a6c288f7f3aeaf48f13bb48536081da9ad68c7aa4e93e5222e`（GPU0）[C07][C08]
- N1 0.1 m：`4412011e404a11268aebb59b26d23af21dc774f48e20540507213d4703de9eb5`（GPU1），`13e5b9e7ff41bd9c99d088b181824b7507f39379bb2c7d82ad24eaef739483fd`（GPU0）[C09][C10]
- N1b 0.1 m：`822199e598d32239c187645f50e41d9b3e6fc925ec1a971cda0215768de0bbd2`（GPU1），`111c60b393b71e44b058a4941faa18b7633bdef4d030da5fa1c86a13f177a7f3`（GPU0）[C11][C12]
- N2 0.01 m：`029a3bc597a668ec4e10f1e0a155450c4ae0e5af2f3c8566393a3ac38396a9db`（GPU1），`57100a5b2b48192f45aafca7e59c7bcbe1ca8fe90e267f68f6b4396b0b3ad66f`（GPU0）[C13][C14]

**条件不变** [C21]：
- 正式账本整份读回通过以后才开始。
- 零幅 V 和 R 都通过，才开始正幅。
- 零幅不过就停下，报告我。

**放置：** 用 `place_release.py`，参数是本件、本件填好时间后的摘要、本件旁边那份 PASS 回执 [C02]。

## 3 07、08 自动续训

收到你的回执 [C22]：两个看守都停在 WAIT_FIRST_LAUNCH [C23]。第 3 条命令返回 1，原因是续训记录还没有生成，这一点我接受 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\*
READ   | pc  | T5\cl1020_mtr_resume_release
RUN    | pc  | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\place_release.py
WRITE  | 118 | /home/thsxw/mtr_eval_118_20261212
WRITE  | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/noise_4090_20261212
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md | d56c68d50aaf59abc8fd3abc9d44e0cde00c907d7b2efe9833be35edcfccecdd
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\place_release.py | ce0285dcd7b8f5a3ad7644d562edf2f7707d442a9100a21cefa7dd23beca01d2
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_zero_s06_gpu1.json | f5e6a72198b27bc54787821ecbb8650948e761e5aab92ffa3bb2719df61999dc
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_zero_s06_gpu0.json | 0ca9a9dd123da246d419a0e7080b292682261e6b4496e0dac7379d345c6f7209
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1_zero_s06_gpu1.json | 033925b05a221474a246cdf409d729093e5e5707777a5c29e56c7f509c636c5a
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1_zero_s06_gpu0.json | a1f14978f2fe0492e59b183ad1e0142602ce29cf8dec49037cb139e21260ba80
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_01m_s06_gpu1.json | 9ffc3d5cad20e04afd5d2602f48302d9e90fc882f5d1140e88ea791785563bf7
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_01m_s06_gpu0.json | 5f56d72ddab8b1a6c288f7f3aeaf48f13bb48536081da9ad68c7aa4e93e5222e
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1_01m_s06_gpu1.json | 4412011e404a11268aebb59b26d23af21dc774f48e20540507213d4703de9eb5
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1_01m_s06_gpu0.json | 13e5b9e7ff41bd9c99d088b181824b7507f39379bb2c7d82ad24eaef739483fd
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1b_01m_s06_gpu1.json | 822199e598d32239c187645f50e41d9b3e6fc925ec1a971cda0215768de0bbd2
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n1b_01m_s06_gpu0.json | 111c60b393b71e44b058a4941faa18b7633bdef4d030da5fa1c86a13f177a7f3
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_001m_s06_gpu1.json | 029a3bc597a668ec4e10f1e0a155450c4ae0e5af2f3c8566393a3ac38396a9db
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\jobs\prod_noise_n2_001m_s06_gpu0.json | 57100a5b2b48192f45aafca7e59c7bcbe1ca8fe90e267f68f6b4396b0b3ad66f
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\ledger_4090_r3.py | 71 | contains "job['purpose'] == 'production' and (job['zero']"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\cl286_forward.py | 99 | contains ".astype(np.float64) + dx).astype(x.dtype)"
C17 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 32 | contains "不先把位移舍入到 float32"
C18 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 20 | contains "每个动作与正式账本同键的动作逐位一致"
C19 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_31_118GPU0_AFTER_K4.md | 13 | contains "K4 不通过"
C20 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 96 | contains "每颗种子 R(0.01 m) 的点值 ≥ R(0.1 m) 的点值"
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\tools\chain118.py | d14b9634f3311fa98443c8726a9b0c3b91b765be41c0473eb6bd02f8bb324366
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\DELIVERY_CL1017_21_RESUME_ARMED_20261212.md | 95e1efe7394c67714ca83a76368a9fefd5ca2823cf8ad71d1a3249e2bf1ee7bc
C23 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\records\arm_real_03_read.txt | regex "event": "WAIT_FIRST_LAUNCH" | exactly 2
N01 | nocode | coordinator's checks and release conditions
```
