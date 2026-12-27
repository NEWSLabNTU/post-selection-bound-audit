# 服务器进程归属核对：MTR WOMD 线靠 PC 维持的只有一个读数器，已移到 139 与 133 的 tmux

Tier 1 - 若写错，断网时会有进程停下或一次读数丢失；恢复途径：噪声段与证书都能从已落盘处接着跑，本次没有改动任何在跑的程序 [N01]。
Action: none

写于 2026-12-13 01:01，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：负责人 Leo 当天在本会话的原话 [N01]：

> 半夜 SSH 可能超时，服务器进程和等待任务尽量搬到服务器的 tmux 上，以免因 SSH 超时导致延后。请检查你在服务器上的训练、等待器和接续：凡是靠 PC 端 SSH 维持的，在不改判据、不读真值的前提下移到服务器 tmux 里，记录前后状态；搬动若会改变已放行的字节或流程，先停下报告。不要打断正在跑的训练。

服务器时刻都是该机时钟，139 比本机慢约 3.5 分钟。

## 1 结论

- **证书、噪声队列、取回和触发程序本来就都在服务器 tmux 里**，搬动前没有一个挂在 SSH 会话下 [C01][C02]。两台的登录管理都设为登出时不清理用户进程 [C03][C04]。
- **靠 PC 维持的只有一个定时读数器**，它只读不写，但连不上时不重试，那次读数就没有了 [C05]。现在改由两台服务器各自每 30 分钟读一次、写在本机 [C06][C07]，PC 只来取。
- **没有需要停下报告的搬动**：放行过的程序、队列、HOLD 文件都没有动，没有发信号，没有删除，没有读标签 [N01]。
- **核对时发现我昨晚报的证书结束时刻是错的**，见第 4 节。它影响您 CL1023 里的时间表。

## 2 搬动前后

| 主机 | 搬动前 | 搬动后 |
|---|---|---|
| 139 | 本线 7 个 tmux 窗口 | 8 个，原有 7 个的进程号都没变，新增 `obs` [C08] |
| 133 | 本线 6 个 tmux 窗口 | 7 个，原有 6 个的进程号都没变，新增 `obs` [C09] |
| 241 | 没有本线的进程 [C10] | 没有动 |
| PC | `watch_gate_r1.sh` 定时连两台读数 | 已停；换成 `watch_gate_r3.sh`，只取服务器上的快照，连不上每 4 分钟重试，最多 4 次 [C11] |

- 133 同时多出的 `dense08_follow133` 窗口是 DenseTNT 线自己开的，不是我的 [N01]。
- `obs` 的内容：`observe_r1.sh` [C12] 定时运行 `reader_r1.sh` [C13]，后者就是 PC 以前发过去的三份只读脚本，内容没有改。它只写自己的文件夹，队列做完后自己结束，最长 5 天 [C14]。
- 装好后断开连接，再连上去看，`obs` 仍在 [C15][C16]。
- 本机替身测试 3 例通过 [C17]；第一次有 2 例没过，原因是给的时限比本机起进程的时间还短，被测程序没有改 [C18]。

## 3 搬不动的

- **PC 上的取数与写回报**：要由本会话来做。PC 关机只会推迟回报，不会丢读数，也不影响服务器上的运行 [N01]。
- **服务器重启**：tmux 里的程序不会自己再起来，需要人重新启动。这一点搬动前后一样 [N01]。
- **133 的 NAS 挂载没有设自动重连** [C19]，139 的有 [C20]。这和 PC 无关。133 到 NAS 的连接若断，队列会等着重试，不会算错，但要有人重新挂载。现在有程序正在用它，我没有动 [N01]。

## 4 更正：08 证书与两台的时间

- **我错在哪里：** 昨晚我按“两台一直分着做”外推，报了 12-13 08:34 让出显卡。实际的分界在第一小时就定在第 3645 窗，按规则只能升、不能降 [C21][C22]。133 后来变快，也只做到第 3645 窗就正常结束 [C23]；第 0 到 3644 窗全部由 139 独自做。
- **133 的部分已完成**，并已拷到 NAS 读回核对 [C24]。
- **139 的部分**：按它自己的速度 15.68 到 16.04 动作/秒外推，要到 12-14 01:06 到 01:39 [C25][C26]。两部分合计已完成 55.5% [C27]。
- **对您时间表的影响：** CL1023 估的 12-14 17:28 到 21:43 用了我原来的证书时刻 [C35]，所以不再成立。139 的噪声要等证书做完才开始。新的总结束时刻我在 12-13 12:00 的回报里给出 [N01]。
- 分界规则是已放行的流程，我没有去改。

## 5 133 已经开始噪声段

- 新队列在 00:08:39 接手 [C28]。
- **06 的零幅 32 窗通过**：32 窗逐位相同，不同行数为 0，两个应当失败的对照都失败了 [C29]。
- 第一段已算完 [C30]，核对与 NAS 副本各 1 份 [C31]。两段的启动记录里，`noise_reg.py` 和 `noise_curve.py` 的摘要与登记版一致 [C32]。
- 旧的 float32 队列按预期停在 HOLD 上，没有起跑任何一段 [C33][C34]。

现在没有要您裁定的事。12:00 的回报照常交，那时 139 的零幅核对还不会有结果 [N01]。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\TMUX_COMPARE_02.txt | 2 | contains "139 before working processes 17 kept by {'tmux': 17}"
C02 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\TMUX_COMPARE_02.txt | 6 | contains "133 before working processes 14 kept by {'tmux': 14}"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_75_parts.txt | 25 | contains "KILL_USER_PROCESSES b false"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_75_parts.txt | 25 | contains "KILL_USER_PROCESSES b false"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\gate_cl1037\watch_gate_r1.sh | 6 | contains "timeout 150 ssh -o BatchMode=yes -o ConnectTimeout=20"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_77_observe_install.txt | 4 | contains "every 1800 queue /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212/queue.log"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_77_observe_install.txt | 4 | contains "every 1800 queue /var/tmp/thsxw_mtr_womd_share_pkg_20261212/queue.log"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\TMUX_COMPARE_02.txt | 1 | contains "139 own windows before 7 after 8 changed or gone 0 new cl1017_t139:obs"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\TMUX_COMPARE_02.txt | 5 | contains "133 own windows before 6 after 7 changed or gone 0 new cl1017_t133:obs dense08_follow133:sh"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\TMUX_COMPARE_02.txt | 9 | contains "241 working processes of this line 0"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tmux_audit_20261213\watch_gate_r3.sh | 7 | contains "for try in 1 2 3 4; do"
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tmux_audit_20261213\observe_r1.sh | d73504f996c23ca1b3216798fd21c61eb191d53600827dc647d567afdf001b9a
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tmux_audit_20261213\reader_r1.sh | 6ec12f32dc121f071a158791ab9c9f62b5967faea755aa78ee90d8d8b4f01ac4
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tmux_audit_20261213\observe_r1.sh | 6 | contains "OBS_LIMIT_S:-432000"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_79_whokeeps_after.txt | 4 | contains "OBS_ALIVE 1"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_81_fetch_test.txt | 6 | contains "OBS_ALIVE 1"
C17 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\OBSERVE_TEST_LOCAL_r2.txt | regex ^T[123] PASS$ | exactly 3
C18 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\OBSERVE_TEST_LOCAL_r1.txt | regex ^T[13] FAIL | exactly 2
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_74_whokeeps_before.txt | 12 | contains "sshfs thsxw@140.112.28.100:/home /home/thsxw/labdrive_home -o HostKeyAlgorithms=ssh-ed25519 -o StrictHostKeyChecking=ask"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_74_whokeeps_before.txt | 11 | contains "sshfs -o ro,reconnect,ServerAliveInterval=15"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_75_parts.txt | 2 | contains ""floor": 3645, "rate_b": 14.56"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\s08_r2\s08_parts.py | 17 | contains "The floor only rises"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_75_parts.txt | 13 | contains "PART_END B done 3645"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_75_parts.txt | 14 | contains "B_DONE_AND_COPIED 2026-12-13T00:16:48+08:00"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_A_01.txt | 3 | contains "ssh139_69_cert.txt rate 15.68 end 12-14 01:39"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_A_01.txt | 4 | contains "ssh139_71_now.txt rate 16.04 end 12-14 01:06"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_A_01.txt | 2 | contains "all 55.5 %"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_79_whokeeps_after.txt | 14 | contains "2026-12-13T00:08:39+08:00 SQ_TURN PART_END B done 3645"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_74_whokeeps_before.txt | 60 | contains ""all_windows_bitwise_equal": true, "argmax_probs_flips_total": 0, "controls_failed_as_required": true"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_79_whokeeps_after.txt | 19 | contains "SQ_COMPUTED own 06 reg_0p1m seg_5250_5858"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_79_whokeeps_after.txt | 22 | contains "COMPUTED 1 CLAIMED 0 VERIFIED_LOCAL 1 NAS_COPIES 1"
C32 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_81_fetch_test.txt | regex ^START_CODE \S+ noise_curve\.py:589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18 noise_reg\.py:4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89 $ | exactly 2
C33 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_79_whokeeps_after.txt | 25 | contains "NQ_STOP seed 06: NOISE_DRIVER_HOLD next seg_5250_5858"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_79_whokeeps_after.txt | 45 | contains "OLD_QUEUE_SEGMENTS 0"
C35 | line | T5\cl1023_gate_mtr_womd_supp34_shared_queue\EST_133_WITH_DENSE08_01.txt | 8 | contains "certificate part ends as projected"
N01 | nocode | 执行方对风险、恢复途径、时刻与取舍的判断；没有做的事的说明
```
