F=RECORD_SERVER_TMUX_DENSE08_20261213.md
cat > $F <<'EOF'
# 记录：DenseTNT 08 的服务器任务都不靠 PC 的 SSH 了，开跑后的读数与回读也已搬进 133 的 tmux [C01]

Tier 1 - 若写错，08 账本跑完后读数或回读要重做，多花几分钟；恢复：新程序只读账本，不开跑、不重跑，重读一次即可 [N01]。
Action: run [C02]
Inputs: 负责人 2026-12-13 的要求（凡靠 PC 端 SSH 维持的，在不改判据、不读真值的前提下移到服务器 tmux，记录前后状态）[N01]；补充 CL1017-02 §3 [C01]。下游：08 主账本的进度与回读。

写于 {{NOW}}，「NDPNet 和 DenseTNT 训练准备（2）」执行会话。时间为 UTC+08。

## 1 搬动前（00:50）

- 118 和 133 上本账号的进程，没有一个挂在 SSH 会话下 [C10][C11]。
- **118：**
  - DenseTNT 08 训练（704273、704281）由 init 托管，不在 tmux，也不依赖 SSH。它正在跑，没有动 [N02]。
  - 交接等待程序在 tmux `dense08_handoff118` 里 [C12]。
- **133：** 开跑链在 tmux `dense08_chain133` 里 [C13]。
- **还靠 PC 的有两样：**
  - 开跑后约每 60 分钟一次的读数，和跑完的回读 [C14]；
  - 本机的只读观察。它在 12-12 01:03 之后就停了 [C15]，近 24 小时没有人看日志。两台服务器上的程序没有受影响 [C12][C13]。

## 2 搬了什么

- 133 上新开 tmux 会话 `dense08_follow133`，00:55:28 起好，在等 08 开跑 [C20][C21]。程序是 follow133_08.py [C02]，配置 [C22]。
- **它做什么：**
  - 开跑 15 分钟后回读一次首窗，照 07 的做法；
  - 开跑 90 分钟后读第一次进度，之后每 60 分钟一次 [C23]；
  - 账本退出后做收尾读数和回读，原始输出全部存盘。
- **失败时：** 记下日志尾、退出码、已提交窗数，不重跑 [C24]。
- **没有改动的：**
  - 读数脚本与开跑链用的是同一份，回读脚本与 CL1017-09 交付的是同一份 [C25]；
  - 开跑链和交接程序的字节、门槛、锁、判据都没动 [C26][C27]；
  - 不读标签，不发信号，服务器上不删文件 [N02]。

## 3 搬动前后对比

- 118：前后两次都在的进程 35 个，tmux 会话没有变化 [C30]。
- 133：前后两次都在的进程 30 个 [C31]，tmux 多出 `dense08_follow133` 一个会话 [C32]。消失和新增的其余进程，都是别的脚本里轮换的 sleep [C33]。
- 开跑脚本 00:51 在 133 上又空跑一遍，核对全部通过 [C34]。空闲 25,387 MiB，门槛 4,927 MiB [C35]。

## 4 演练

- 验收计划的摘要 00:53:36 记下 [C40]，第一次部署在 00:53:46 [C41]。
- **第 1 次没有全过 [C42]：**
  - 收尾读数的上限我设了 5 秒，真脚本来不及打开账本。改成 60 秒 [C22]。
  - 另两例退出码都对，是我的检查把 `LEDGER_EXIT 0` 误认成 `EXIT 0`。改的是匹配文字，要查的性质不变。
  - 改动写在补记里 [C43]。
- **第 2 次全部用例重跑，全过 [C44]：**
  - 一例用真脚本的副本改指 133 上已跑完的 07 账本，读到全部窗口，回读 PASS [C45]；07 账本目录前后不变 [C46]。
  - 七例用替身：正常结束，退出码 1，没开跑链就停了，监督进程丢失，脚本摘要不符，回读不过，窗数不全。
- **没演练到：** 60 分钟的真间隔（演练用 4 秒）；服务器重启。

## 5 本机现在的角色

- 换成新的只读观察 [C50]。连不上或应用关掉，服务器上的三个程序照常跑。
- 它只负责叫醒我来报告，不传文件、不开跑 [C51]。

## 6 没有改、请你知道的

- **118 写 NAS 那一刻若 NAS 出错，** 交接程序会带错退出，不会自己重试 [C60]。重试属于改已交付的程序，所以我没动。NAS 挂载从 11-30 起没有断过 [C61]。真出错时，133 只会继续等，不会开跑；要靠 PC 发现后再补。
- 118 和 133 的 tmux 里还有其他会话的任务，不能用 `tmux kill-server` [C30][C32]。
- 服务器重启后，tmux 里的程序都要重新起 [N02]。

## 7 时间估计（不是测量）

- 118 第 29 轮在 23:52:51 训完。按这一轮的用时，约 01:37 完训 [C70]，比上次估的 03:05 早。
- 之后最多约 5 分钟交接，再最多约 5 分钟开跑 [N03]。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 48bb061721f9fbb64682c31c5dacf3189bcc115c5ac9ac3c8eb582fdf6215fed
C02 | exec | @S\follow133_08.py | a2b174f9f2dec2cdbe9b159a7e4654d291caea12561f9e89df555598202b1fda
C10 | line | @S\STATE_BEFORE_AFTER.txt | 4 | contains "other than the survey: 0 []"
C11 | line | @S\STATE_BEFORE_AFTER.txt | 10 | contains "other than the survey: 0 []"
C12 | output | @R\survey118_20261213_01.txt | regex ^dense08_handoff118: 1 windows | exactly 1
C13 | output | @R\survey133_20261213_01.txt | regex ^dense08_chain133: 1 windows | exactly 1
C14 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 42 | contains "之后约每 60 分钟只读一次，直到退出记录与回读"
C15 | line | @D\records\observe08_first_20261212_01.log | @L15 | contains "=== POLL 2026-12-12T01:03:35"
C20 | line | @R\start133_follow_01.txt | 7 | contains "dense08_follow133: 1 windows (created Sun Dec 13 00:55:28 2026)"
C21 | line | @R\start133_follow_01.txt | 10 | contains "WAIT no launch.json yet"
C22 | sha | @S\follow133_real_r2.json | 882b9fbd4350c4c22df4abd553fbe425eb76fd14c3637dc9af84f632cc4f0a86
C23 | output | @S\follow133_real_r2.json | regex ^  .(first_readback_after_s.: 900|first_read_after_s.: 5400|read_every_s.: 3600),$ | exactly 3
C24 | line | @S\follow133_08.py | 178 | contains "done(8, 'LEDGER_FAILED', 'exit code', code, 'windows', doc and doc['windows'], 'nothing rerun')"
C25 | sha | @D\scripts_r2\readback08_root.sh | 4811d95887bcbfa92b6773ae86604486daba94b73a046d83eb67e74ffc8818e2
C26 | sha | @D\server_waiter\chain133_08.py | d1a883be5e3fdf8945f579ade9f3a6fa45f42cab77594d5d9e9f084eec294d63
C27 | sha | @D\server_waiter\handoff118_08.py | 8afb413a7c8b904ffa1ed6be21cc7e6619399291e12886e16311f6398ed820cf
C30 | line | @S\STATE_BEFORE_AFTER.txt | 6 | contains "same pid and start time in both: 35"
C31 | line | @S\STATE_BEFORE_AFTER.txt | 12 | contains "same pid and start time in both: 30"
C32 | line | @S\STATE_BEFORE_AFTER.txt | 9 | contains "['cl1017_t133', 'dense08_chain133', 'dense08_follow133']"
C33 | output | @S\STATE_BEFORE_AFTER.txt | regex ^  (gone|new ) +\d+ TMUX sleep | exactly 6
C34 | line | @R\dry133_l5_02.txt | 12 | contains "DRY_RC 0"
C35 | output | @R\dry133_l5_02.txt | regex free_mib.: 25387, .threshold_free_mib.: 4927 | exactly 2
C40 | line | @S\ACCEPTANCE_PLAN_FOLLOW_DIGEST.txt | 2 | contains "2026-12-13T00:53:36+08:00"
C41 | line | @R\deploy133_follow_01.txt | 1 | contains "PC_START 2026-12-13T00:53:46"
C42 | line | @R\rehearse133_follow_01.txt | 65 | contains "RESULT FAIL"
C43 | sha | @S\ACCEPTANCE_PLAN_FOLLOW_AMENDMENT_02.md | 0c40980f8acaedfc3216aca9c0d6473c956341c40adeecc3d54ae2ded3157ccd
C44 | line | @R\rehearse133_follow_02.txt | 36 | contains "RESULT PASS"
C45 | line | @R\rehearse133_follow_02.txt | 7 | contains "PASS F0_real07 exit 0 expected 0"
C46 | line | @R\rehearse133_follow_02.txt | 15 | contains "PASS X1 07 ledger folder unchanged (names, sizes, mtimes) 3 files"
C50 | sha | @S\observe08_r2.py | 9215cefc60c894c4cf76989bde012381cd41017ed0496273475d934f228381d3
C51 | line | @S\TEST_OBSERVE08_R2.txt | 7 | contains "RESULT PASS"
C60 | line | @D\server_waiter\handoff118_08.py | @L60 | contains "done(1, 'ERROR')"
C61 | output | @R\survey118_20261213_02.txt | regex start Mon Nov 30 23:43:55 2026 . sshfs thsxw@140\.112\.28\.100:/home /home/thsxw/labdrive_home | exactly 1
C70 | line | @S\ETA118_20261213.txt | 1 | contains "ESTIMATE training end 2026-12-13 01:37 +08:00"
N01 | nocode | 负责人 2026-12-13 在本会话的要求，与执行会话对影响和恢复办法的判断
N02 | nocode | 执行会话自己的工程处理与进程说明，事后记录
N03 | nocode | 执行会话的推导与估计，已在正文标明
```
EOF
L15=$(grep -n "=== POLL 2026-12-12T01:03:35" dense08_ledger/records/observe08_first_20261212_01.log | cut -d: -f1)
L60=$(grep -n "done(1, 'ERROR')" dense08_ledger/server_waiter/handoff118_08.py | cut -d: -f1)
sed -i "s/@L15/$L15/; s/@L60/$L60/; s/@S/T5\\\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\\\dense08_ledger\\\\server_tmux_20261213/; s/@R/T5\\\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\\\n0_entry\\\\records/; s/@D/T5\\\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\\\dense08_ledger/" $F
grep -n "@\(S\|R\|D\|L\)" $F; grep -n "^C15\|^C60\|^C23" $F; sha256sum $F
