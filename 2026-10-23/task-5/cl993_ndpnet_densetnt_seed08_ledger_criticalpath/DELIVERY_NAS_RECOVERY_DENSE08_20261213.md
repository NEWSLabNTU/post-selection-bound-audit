# 交付：118 写 NAS 出错后的补救办法，已备好、已用替身演练，没有部署

Tier 2 - 若写错，补救时交出去的权重不对或 08 账本开了两次，损失最多一天的 133 时间；恢复：新目录和旧目录都留着，停下后换新目录再交一次 [N01]。
Action: run [C01]
Inputs: 科研（8）对 NAS 重试的答复（现在只准备、不部署；用新的交接目录名，不删除 NAS 上的东西，替身演练过；真出现 EXIT 1 ERROR 时报告，再由科研（8）放行）[N01]。下游：只在 118 交接出错时用；不出错就不用。

写于 2026-12-13 01:17，「NDPNet 和 DenseTNT 训练准备（2）」执行会话。时间为 UTC+08。

## 1 现在的状态

- `handoff118_08.py` 没有改，也没有停。01:16 它和 133 的开跑链、接续程序都在 tmux 里 [C10][C11][C12]。
- 补救用的真目录、真配置、真日志在 118、133 和 NAS 上都还不存在 [C13][C14]。

## 2 请放行时引用的两份脚本

真出现 `EXIT 1 ERROR` 时，我把日志尾和报错原文报给你。你放行后，我按顺序各跑一次：

1. **118：** `release118_recover.sh` [C20]。
   - 它先查原日志最后一行是不是 `EXIT 1 ERROR`，不是就拒绝 [C21]。
   - 是，就放上补救程序 `recover118_08.py` [C01]，在 tmux `dense08_recover118` 里起。
2. **133：** 118 出现 `EXIT 0 RECOVERED` 后，跑 `release133_recover.sh` [C22]。
   - 它用同一个、没有改动的开跑链程序，在 tmux `dense08_chain133_r2` 里再起一条 [C27]。
   - 配置与现行配置的差别是三处：名字、日志、交接目录 [C23]。门槛 4,927 MiB、锁、判据都一样。

另备一份 `release133_follow_if_ended.sh` [C24]：现有的接续程序若已停，才用它重起读数和回读。现有的还在跑就不用，它会自己接上 [N02]。这一份没有整体跑过。

## 3 补救程序怎么做

- 动手前再查一遍：原日志以 `EXIT 1 ERROR` 结束，原进程已不在。权重和回执用原程序自己的检查函数再核一遍 [N02]。
- 写进新目录 `dense08_handoff_r2_20261213.attempt_01`，逐个回读核对，最后改名成 `dense08_handoff_r2_20261213`。133 看到的要么没有，要么完整 [N02]。
- 又遇 NAS 出错，就隔 60 秒换下一个编号再试，直到 12-14 11:30 [C25][C26]。
- **不删除任何东西：** 出错的旧目录和失败的尝试都原样留着。
- 原目录若其实已经完整，它就不写第二份：133 现有的开跑链会自己用 [C34]。

## 4 演练（01:13–01:16，都在 CPU 上）

验收计划的摘要在第一次运行前记下 [C30][C31]。故障由没有改动的原程序产生，I/O 错误从外面注入。

- **118，22 项全过 [C32]：**
  - 原程序在建目录、写权重、写回执、写清单时各出错一次，都补救成功。
  - 补救中途又出错两次，第三次成功，失败的两次还留着 [C33]。
  - 应当拒绝的都拒绝，NAS 没有变化：原程序还在等 [C35]；回执摘要改了一个字符 [C36]；新目录名已存在 [C37]。
- **133，6 项全过 [C38]：** 新旧两条开跑链同时在、共用一把锁，一共开跑一次 [C39]；旧链到上限自己退出，没有开跑 [C40]。
- **放行脚本的替身版：** 换了路径、会话名和配置，另在 133 那份加了一行建演练目录。118 的走到 `EXIT 0 RECOVERED` [C41]，133 的走到 `EXIT 0 DONE` [C42]；原日志以别的退出码结束时，118 的拒绝执行 [C43]。

本机上有过一处小错：改演练脚本的那一步报错，我重做后才上服务器；作废的那批文件留在 `unused_draft_00`，没有上过服务器 [N02]。

## 5 这份办法管不到的

- **NAS 卡住但不报错：** 原程序会停在那里，不会写出 `EXIT 1 ERROR`，这份脚本会拒绝执行。我看到日志停住会另外报告 [N02]。
- **其他退出码**（例如回执核对不过）不在这次授权里，出现了只报告。
- 注入的错误不等于真断网；真 NAS 断开几分钟时的表现没有试过。
- 本机的只读观察每 10 分钟看一次。应用关着时我收不到，报告会晚。

## 6 留在服务器上的演练文件（没有删）

- 118：`dense08_handoff_20261212/reh_recover_01`；
- 133：`dryrun/recover_rehearsal_01`、`dryrun/rate1h_rehearsal_R1`、`dryrun/rate1h_rehearsal_R2`；
- NAS：`dense08_handoff_rehearsal_20261212/recover_01`。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\nas_recovery_20261213\recover118_08.py | 70f3881728495158b8cbd5885aceceea3a6e15c5220dcddbbdc47a718ea0bb9d
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\forms118_read_01.txt | regex ^dense08_handoff118: 1 windows | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\forms133_read_01.txt | regex ^dense08_chain133: 1 windows | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\forms133_read_01.txt | regex ^dense08_follow133: 1 windows | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\forms118_read_01.txt | regex ^absent | exactly 4
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\forms133_read_01.txt | regex ^absent | exactly 4
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\nas_recovery_20261213\real\release118_recover.sh | 429f366ad4459a28cf1360ea7c36455c05518bb33409467f3223e1f0f5c98c17
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\nas_recovery_20261213\real\release118_recover.sh | 3 | contains "REFUSED: the original handoff did not end with EXIT 1 ERROR"
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\nas_recovery_20261213\real\release133_recover.sh | e6e7fccfacf4730b7847d2fe062f73ac9f79f4e68594ee9749d45888d9a3be1a
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\nas_recovery_20261213\make_recovery.py | 32 | contains "== ['handoff_dir', 'log', 'name']"
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\nas_recovery_20261213\real\release133_follow_if_ended.sh | dca77546fdf3802bedbaa34c9dedf9b682fcc8b4c779d87d020b75e2f49b7664
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\nas_recovery_20261213\real\recover118_real.json | regex ^  .cap.: .2026-12-14T11:30:00.08:00.$ | exactly 1
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\nas_recovery_20261213\real\recover118_real.json | regex ^  .retry_s.: 60,$ | exactly 1
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_waiter\chain133_08.py | d1a883be5e3fdf8945f579ade9f3a6fa45f42cab77594d5d9e9f084eec294d63
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\nas_recovery_20261213\ACCEPTANCE_PLAN_RECOVERY.md | d80ccc72b0405f63856ecbb1aca9c858076f3d553ea07c35250da14dd3c5234e
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\nas_recovery_20261213\ACCEPTANCE_PLAN_RECOVERY_DIGEST.txt | 2 | contains "2026-12-13T01:13:05+08:00"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearse118_recover_01.txt | 34 | contains "RESULT PASS 22 checks"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearse118_recover_01.txt | 22 | contains "PASS P4 the two failed attempts are still there"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearse118_recover_01.txt | 26 | contains "PASS N1 recovery exit 9 (expected 9), nothing written"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearse118_recover_01.txt | 31 | contains "PASS N2a original still waiting: recovery exit 8 (expected 8), nothing written"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearse118_recover_01.txt | 28 | contains "PASS N3 recovery exit 3 (expected 3), nothing written"
C37 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearse118_recover_01.txt | 30 | contains "PASS N4 recovery exit 7 (expected 7), nothing written"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearse133_recover_01.txt | 16 | contains "RESULT PASS 6 checks"
C39 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearse133_recover_01.txt | 10 | contains "PASS A1 recovery chain launches once while the old chain waits exit 0 count 1"
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearse133_recover_01.txt | 11 | contains "PASS A2 the old chain never launches and ends by its cap exit 6"
C41 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\form118_pos_01.txt | 15 | contains "EXIT 0 RECOVERED"
C42 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\form133_pos_01.txt | 19 | contains "EXIT 0 DONE"
C43 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\form118_neg_01.txt | 8 | contains "REFUSED: the original handoff did not end with EXIT 1 ERROR"
N01 | nocode | 科研（8）的答复由负责人在本会话转来，与执行会话对影响和恢复办法的判断
N02 | nocode | 执行会话对自己程序行为和工程处理的说明，程序全文见 C01
```
