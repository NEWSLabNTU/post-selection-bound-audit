# 给统筹：第 13 条 G_rank 批大小上界与峰值（NDPNet T1）

Tier 3 - 若算错，T1 全步数策略训练可能在花费之后因内存出错，或峰值证据不合；起跑之前都能改正 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-24 15:26，台北时间。回统筹 12-24 验收第 3 条 [C01]。没有碰标签，没有超过上限，也没有说不清的地方，所以没停。**首读没有批**；照第 5 条，主线总表读完 2a 的不同、本条有结果之前不起跑 [C02]。没有用 Workflow 或多代理。

## 一、结果

1. **上界：每步最多 539,712 行** [C03]。每步抽 64 个窗（有放回）[C04]，每个窗送进全部 31×L 行 [C05][C06][C07]，另加两边各 64×512 行配对 [C08][C09]，所以行数 = 65,536 + 31×（抽到的 64 个窗的 L 之和）≤ 65,536 + 64×31×max L。
2. **max L = 239**，只有 1 个窗 [C10]。这是在 241 上用 kit05 自己的 ledger.roster 读真实名册和缓存数的，两份文件的摘要都与放行件相同 [C11]；5,858 窗里 3,247 个有菜单 [C12]。参考：有菜单的窗平均 L 约 29.8 [C10]，按平均算每步约 124,598 行 [C03]。
3. **这一步的内存：不超过 2,552,816 KiB（约 2.43 GiB）**。同一解释器、8 个线程、T1 的 8 个核，用随机数造满尺寸的训练表（2,996,460 行）[C13]，照 core.py 那一步原样复制（取行、前向、两项损失、反向、AdamW）跑 539,712 行，进程峰值没有升高 [C14][C15]。所以这一步占的内存不超过“步前峰值减步前常驻” = 4,536,336 − 1,983,520 KiB [C16]。这是上界，不是这一步的实际用量：步前峰值是造随机表时留下的。
4. **推出的峰值：不超过 19,129,852 KiB（约 18.24 GiB）**，即 r08 整链实测峰值 16,577,036 KiB [C17] 加上第 3 条的上界。这样加是偏大的，理由两条：
   - r08 的合成真值 30 帧全有效 [C18]，所以 r08 用全部 3,247 个菜单窗训练，固定的训练表已是最大；正式只会小于或等于它。
   - 演练的策略训练也是 8 个线程 [C19]，线程池已含在 r08 的峰值里。
5. **与 32 GiB 上限比：约 57%，余约 13.76 GiB**（33,554,432 − 19,129,852 = 14,424,580 KiB）[C20]。与演练验收的峰值要求 22,372,084 KiB 比：也低，余 3,242,232 KiB（约 3.09 GiB）[C21]。

## 二、开始和结束

- 241 记录 #11464，15:23:46 开始，15:23:52 结束，退出码 0，用时 5 秒 [C22][C23][C24]。只读名册和缓存，没有打开场景、定位文件或真值；正式根目录不在 [C25]。我在任何服务器上都没有在跑的进程。

## 三、做法的局限

- 第 3 条用的是复制的那一步，不是调用正式函数本身。正式那一步另有几个按窗拼起来的小数组，我没有量；按行数估计是几十 MB 量级，相对余量很小（估计，不是实测）。
- 抽窗有放回，同一个窗可以被抽 64 次，所以用 64×max L。若每个窗最多抽一次，上界是 347,884 行 [C03]，这里不用。

## 四、下一步

- 第 2 条的资格回执结果转来后，我把它和本条一起写进走查表、证据清单 03（新文件，取代 02），只改第 01 条那一处和第 19 步、峰值那一项。在那之前不改 02。
- 首读批示到之前，我不动 241。

## 五、要统筹定的事

- 没有新的。

## 六、文件

- 检查程序 T5\cl1329_keyan11\ndp_t1\r5\l241\chk13_01.py [C26]，发送脚本 run_chk13_01.sh [C27]，241 原始输出 run_chk13_01_call01.txt（同目录）[C22]。

```claims
C01 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_E49F_GRANK_20261224.md | 6 | contains "第 13 条现在算，不碰标签。报上界是多少、据此推的峰值与 32 GiB 上限相比如何。"
C02 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_E49F_GRANK_20261224.md | 8 | contains "主线总表读完 2a 的不同、第 3 条有结果之前，不起跑。"
C03 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 11 | contains "A_BOUND rows_max 539712 = 65536 + 64*31* 239 \| distinct_top64 347884 \| at_mean_L 124598"
C04 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 522 | contains "picks = weighted_draw(rng, wcdf, cfg.rank_windows)"
C05 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 534 | contains "seg_rows.append(np.arange(a0, a0 + n))"
C06 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 458 | contains "n_act = dev.n_rows[wins]"
C07 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 106 | contains "counts = np.array([K*len(scenes[i]["outside"]) for i in eligible])"
C08 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 24 | contains "RANK_WINDOWS, RANK_PAIRS, RANK_EPS_MM = 64, 512, 0.01"
C09 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 542 | contains "allrows = torch.from_numpy(np.concatenate([R, A, B])).to(dev_t)"
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 9 | contains "A_L max 239 count_at_max 1 mean_nonzero 29.769"
C11 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 7 | contains "A_DIGESTS roster True cache True"
C12 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 8 | contains "A_WINDOWS 5858 with_menu 3247 empty 2611"
C13 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 12 | contains "B_TORCH 2.11.0+cu128 threads 8 numpy 2.2.6"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 16 | contains "B_STEP rows 539712 loss_finite True"
C15 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 16 | contains "HWM_before 4536336 HWM_after 4536336 HWM_rise_kib 0"
C16 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 13 | contains "B_BASE table_rows 2996460 VmRSS_kib 1983520 VmHWM_kib 4536336"
C17 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 33 | contains "E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084"
C18 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 102 | contains "Valid on all 30 frames, as the registered population (validity all30)."
C19 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 276 | contains "# Policy training: the core's default threads (8); a rehearsal may shorten the budgets."
C20 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 34 | contains "读本内存上限 32 GiB"
C21 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 33 | contains "limit_kib 22372084"
C22 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 22 | contains "[ssh_log] #11464 host=10.4.42.241 rc=0"
C23 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 1 | contains "2026-12-24 15:23:46 CHK13 start"
C24 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 6 | contains "2026-12-24 15:23:52 CHK rc=0 seconds=5"
C25 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 18 | contains "AFTER real_root=ABSENT restricted=ABSENT"
C26 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\chk13_01.py | 44f580436a312b7fcc52f1fc973c5bb616562fdede16c6e6be09a22e93cf80cb
C27 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01.sh | 39a0e32b178a83c36329792883cd4a9ce2c00ca807ea307c7c14474054944b78
N01 | nocode | 分级说明，不断言代码
```
