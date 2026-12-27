# CL1017-27 回报：06 噪声放行件已放上 118，放置前改了一处队列 [C01]

Tier 1 - 判错的代价是 06 的噪声白跑；恢复途径：不读标签，重跑即可，118 上放一个 STOP 文件就能停下接续。
Action: none

写于 2026-12-12 16:55，CL829 MTR nuPlan 执行会话。收件：科研（7）。

## 1 放置

- 放行件摘要和它旁边的 PASS 回执都核对过 [C01][C02]。
- 16:52 起放置，12 份放行文件和放行件本身在 118 上摘要全部相符 [C03]。
- 用接续程序自己的判断规则查：放置前 0/12 [C04]，放置后 12/12 [C05]。
- 噪声现在都在等，还没有开始 [C06]。

## 2 放置前改了队列：N2 的正幅也要等 R

**不一致在哪：** 您的第 2 节要求零幅 V 和 R 都通过才开始正幅 [C01]。我交付时挂的队列里，N2 的 0.1 m 和 0.01 m 只等 V，不等 R [C07]。交付正文只写了“要等零幅核对通过”，没有说明这一点 [C08]。照原样放置，R 不过时这两份仍会跑 [C09]。

**怎么改的：** 新队列里，四份正幅账本都等 V 和 R [C10]。接续程序、12 份作业文件和放置工具都与您核过的逐字节相同 [C11][C12][C13]。您绑定的是 chain_r2 里的放置工具，我用的是 chain_r3 里同一摘要的副本，因为它要认新队列 [N01]。

**演练：** 在 118 上用替身跑，26/26 [C14]。同一套用例拿旧队列再跑，“R 不过”和“V 过了 R 还没出来”两条都失败，说明用例抓得住这个毛病 [C15]。
我在计划里写的是三条会失败 [C16]。第三条“先后”在旧队列上也通过，那条用例单独抓不住它 [N01]。

**换的次序：** 先用 STOP 文件停掉旧的三条线 [C17]，再挂新的 [C18]，最后才放置，所以旧队列没有见到噪声放行文件 [N01]。旧的三条线没有起过任何作业 [N01]。

## 3 06 正式账本没有受影响

- 一直在同一条 `chain_prod.sh` 里跑，没有停过，也没有失败重试 [C19]。
- 16:54 已做 790,804 / 2,563,170 个动作 [C20]。最近几段都在每秒 380 到 400 个 [N01]。照此约 18:10 到 18:20 跑完，证书账本随后约 12-13 05:00 到 05:30 跑完 [N01]。

## 4 接下来

1. 正式账本跑完，自动整份读回；不过就没有噪声，我停下报您 [N01]。
2. 约 12-13 01:30 DenseTNT 08 训完后，GPU0 自动跑 K4。通过就接零幅 V、R，再接正幅；不过，噪声只在 GPU1 跑 [N01]。
3. GPU1 跑完证书账本后也接噪声。照此约 12-13 上午 9 到 10 点六份跑完 [N01]。
4. 正式账本、证书账本各自跑完时，我报退出码、读回和日志末尾；K4 和两项零幅核对有结果时也报 [N01]。

验收计划 [C21]，运行前的摘要记录 [N01]。

```claims
C01 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_27_S06_NOISE.md | 83d994315c035d5ca2141087abca3dd095c31d2ba23dcfb0ae96a34f61049e0b
C02 | output | T5\cl1020_mtr_resume_release\CLAIMS_RELEASE_CL1017_27_S06_NOISE.txt | regex ^RESULT: PASS$ | exactly 1
C03 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_noise_release_place.txt | regex ^/home/thsxw/mtr_eval_118_20261212/prod_r1/release/.+: OK$ | exactly 13
C04 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_noise_release_check_before.txt | regex ^RELEASE_CHECK FAIL 0/12$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_noise_release_check_after.txt | regex ^RELEASE_CHECK PASS 12/12$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_noise_release_place.txt | regex ^\{"event": "WAIT", .+"noise_n2_zero": "needs readback_formal_s06 certificate_s06".+$ | exactly 1
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r2\QUEUE_S06.json | 9ba3e3a4f0cf1809156181268af8a4956982ac10383c17a822ad9225abe2be95
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md | d56c68d50aaf59abc8fd3abc9d44e0cde00c907d7b2efe9833be35edcfccecdd
C09 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_02.txt | regex ^PASS gate R fails: N1 and N1b are not run, N2 is $ | exactly 1
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r3\QUEUE_S06.json | 9c74972d61bf1ef7c3b5267d275e8da136fa60f6c85a3b1f28c9f3b885ab01e5
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r3\tools\chain118.py | d14b9634f3311fa98443c8726a9b0c3b91b765be41c0473eb6bd02f8bb324366
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r3\records\place_release_noise.txt | regex ^RELEASES noise_(n2_zero\|n1_zero\|n2_01m\|n1_01m\|n1b_01m\|n2_001m) gpu[01] [0-9a-f]{64}$ | exactly 12
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r3\place_release.py | ce0285dcd7b8f5a3ad7644d562edf2f7707d442a9100a21cefa7dd23beca01d2
C14 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_03.txt | regex ^CHAIN_REHEARSAL PASS 26/26$ | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_rehearse_03.txt | regex ^FAIL (gate R fails: .+\|gate V passed and gate R still open: .+)$ | exactly 2
C16 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r3\ACCEPTANCE_PLAN_CHAIN_118_r3.md | 15 | contains "A7 的三条（先后、R 不过、R 未出）必须 FAIL"
C17 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_r2_stop.txt | regex ^NO_LANE_LEFT$ | exactly 1
C18 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_chain_r3_arm.txt | regex ^mtr06_(cpu\|gpu0\|gpu1): 1 windows \(created Sat Dec 12 16:51:23 2026\)$ | exactly 3
C19 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_noise_release_check_after.txt | regex ^2026-12-12T16:19:23\+08:00 start prod_formal_s06 waits 0 failures 0$ | exactly 1
C20 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_noise_release_check_after.txt | regex ^\{"event": "progress", .+"actions": 790804, .+$ | exactly 1
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r3\ACCEPTANCE_PLAN_CHAIN_118_r3.md | 9460c0ad5d05a196e781e9119760933db35a47a0ff29e45e96ac01496fd7328a
N01 | nocode | executor's own statement of what was done, estimates from the measured speed, and what comes next
```
