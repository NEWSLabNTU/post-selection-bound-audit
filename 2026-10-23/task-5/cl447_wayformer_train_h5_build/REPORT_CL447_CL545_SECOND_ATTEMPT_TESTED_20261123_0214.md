# CL447：CL544、CL545 执行报告——第二次尝试已建好、测过；启用只差一项裁定（2026-11-23）

- 用处：0019 等串行锁时最后两批仍有监视，而“write_accept 必须已通过”与逐批 17 项回执核对都不放宽。
- 裁定：CL544 `3c4707c878f29e4825fdf1754a821a2228a1084e7c4d06f05b8e35d840ecd047`；CL545 `108aef4a18c4dca4e7e446862369d8e1c6d32300ecdc075b741b204c27c700cc`。
- 时间：未注明的是本机时钟；243 慢约 175 秒。

## 0. 结论

1. **CL545 第 1 节做完了：** 判断脚本、放行 v4、步骤、流程、pins（`bc7a4d8149e8b2c58449c258e6a13f47895742b6da1b2246ece79328d77fbf04`）。一轮审读之后只测了一次：**99 例全部如预期**（原 58 例不变，另 41 例）。
2. **243 上的只读预跑通过：** 部署的驱动与配置的摘要都与本机相同，补上了上次没核成的配置一项。真实输出上 0019 的五项不全成立，如预期。
3. **还没有启用。** CL544 第 2 节的 `test_release_v4` 有我写的错，E01–E08 八例必不通过，所以那唯一一次我没有运行。**请裁定第 1 节的一行改动，最迟约 05:30。**
4. 没有裁定时：用冻结的那一套（pins `eb882b3ceb943d1bf7bda2a54eae72af022756059b7174f2aa83ca9174b0bce5`，本轮重算未变）；(b) 不成立就停下报告，不查询、不做第二次尝试。
5. 真实的确认表、v8、两种尝试标记、启用文件都不存在。243 上本轮只有那一次只读预跑；没有写入，没有信号。

## 1. 请裁定：`test_release_v4` 第 529 行

- **用处：** 让 CL544 第 2 节那唯一一次测试真的测到它要测的 15 例。
- **事实：** 第 529 行把两份清单按相对路径交给 `check_start_v5.py`，后者按当前目录打开；替身里的文件不在那里。真实的步骤脚本传绝对路径，所以只是测试错。原始值：

```text
=== V1
## check_start_v5.py : lines matching 'open\\(listed|BEFORE, FROZEN, REH|os\\.path\\.join\\(B, p\\)'
  31: B, T5, BEFORE, FROZEN, REH, POLL, WOUT = sys.argv[1:8]
  46:     rows = [x.split(None, 1) for x in open(listed, encoding='utf-8').read().splitlines() if x.strip()]
  50:         check('%s %s' % (label, os.path.basename(p)), sha(os.path.join(B, p)) == h, h[:8])
matches=3
## test_release_v4.py : lines matching "def go\\(|return subprocess\\.run\\(args|^\\s+'records/watch_v8/pins_v2\\.sha256', 'records/"
 153: def go(args):
 154:     return subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True)
 529:             'records/watch_v8/pins_v2.sha256', 'records/watch_v8/event_%s/release.sha256' % S,
matches=3
## steps_v8_v2.sh : lines matching 'check_start_v5'
  44:   python -B "$C/check_start_v5.py" "$B" "$T5" "$PINS" "$R/event_$REL/release.sha256" "$R/event_$REL.txt" "$P" "$W" > "$R/poststart_${T}_check.txt" 2>&1
matches=1
=== V2
given=records/watch_v8/pins_v2.sha256 resolves=D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/pins_v2.sha256 exists_now=False
given=records/watch_v8/event_20261123T063000/release.sha256 resolves=D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/event_20261123T063000/release.sha256 exists_now=False
=== V3
ledger event=space_gate batch_id=train-s02-batch-0016 t=2026-11-22T20:10:33+0800 keys=['batch_id', 'cap_bytes', 'cap_ok', 'dev_reserve_bytes', 'event', 'floor_bytes', 'floor_ok', 'free_after_worst_case', 'free_bytes', 'inflight', 'inflight_unwritten', 'ok', 't', 'this_reservation', 'wayformer_after_worst_case', 'wayformer_committed_bytes']
picked event=space_gate batch_id=train-s02-batch-0016
=== V4
## release_v8_v3.py : lines matching 'write_accept|d243_write_to_expect|unparsed_lines|release_attempt_0019|event_\\$\\{3|event_. \\+ stamp'
  45: ATTEMPT = 'records/watch_v8/release_attempt_0019.txt'
 170:     need('P the run directory names that poll', os.path.basename(run.rstrip('/')) == 'event_' + stamp, stamp)
matches=2
## steps_v8_v2.sh : lines matching 'write_accept|d243_write_to_expect|unparsed_lines|release_attempt_0019|event_\\$\\{3|event_. \\+ stamp'
  21:   OUT=$R/event_${3:?}.txt
matches=1
```

- **我的决定（获批才做）：** 用 `code/watch_v8/test_release_v4b_proposed.py`（`47fc79911796b2bed14227f19e7467f4032f9ef1192ba7d4e9d1d7b3d2b1c0ba`）代替 `test_release_v4.py` 运行那一次；预期不变，73 例。差别只有：

```diff
529c529
<             'records/watch_v8/pins_v2.sha256', 'records/watch_v8/event_%s/release.sha256' % S,
---
>             b + '/records/watch_v8/pins_v2.sha256', b + '/records/watch_v8/event_%s/release.sha256' % S,
```

```text
python -B code/watch_v8/test_release_v4b_proposed.py <B> <T5> "C:/Program Files/Git/usr/bin/bash.exe" <B>/records/watch_v8/pins_v2.sha256 <B>/raw/watch_v3g_v7/state_20261123T005118 <B>/records/watch_v8/t4 > records/watch_cl544/test_v4b_run1.txt
python -B code/watch_v8/enable_pins_v3_v1.py . records/watch_cl545/test_second_run1.txt records/watch_cl544/test_v4b_run1.txt
```

- 第二行是唯一会启用的脚本：两次测试都全过、最近一轮里没有 0019 的事件、没有任何尝试，才写启用文件；第二次尝试的前提还要求启用时间早于 (a) 那一行。现在试运行如预期只停在“73 例”一项，什么也没写：

```text
expected before the run: exit 1; E1 E2 E4 E5 OK; E3 alone STOP (test v4b not run); pins_v3.enabled not written
E1 pinned files                              OK 36 files []
E2 CL545 test 99/99                          OK PREP_TEST PASS cases=99 bad=0
E3 CL544 section 2 test 73/73                STOP 
E4 no 0019 event in the newest judged poll   OK state_20261123T015142 age=21 []
E5 no attempt, not enabled yet               OK []
ENABLE STOP
```

- **理由：** 改的只是测试自己传参的路径；不改被测脚本、用例与任何预期。`pins_v2`（`5ea5c54e5526a07ff73723526a0d363bd18ea83aee715f1a8bcaf9941b0c57b3`）只是这次测试要吃的清单，不是切换。
- **主要风险：** 73 例里有三例证明力弱于名字（第 4 节 test-02、test-05、test-07）；通过也不证明那三点。
- **什么会让我改变：** 有一例不符、或事件已经发生：停下，不启用。
- **备选：** 不批。裁定一不执行，用冻结的一套；代价只是等锁时最后两批没有监视。
- **为什么不自己改：** CL544 点名了这份测试、只许一次、并写明不符就停，比说明 02 B 具体。CL545 只更正了“依赖关系”一条，第 2 节的停下条件仍在。
- **我的两个错：** (1) 请批“只跑一次”之前，没有把新增 15 例逐例推一遍。以后请批一次性测试之前先逐例推演并留档（这次两轮都已这样做）。(2) 提案 v4 丢了“获批后要另写放行脚本”一句，才有了 CL544 那条“依赖关系”。`PROPOSAL_SECOND_ATTEMPT_v1.md` 已被 CL545 取代，撤回，没有运行过。

## 2. CL545：建了什么

预跑（只此一次）：

```text
243 = local wf_driver_v3g.py OK ['476a5ba1050d1f3b241e3b02ca6b2f674b373ca55dbac034bfdb2af58f2ca186']
243 = local wf_config_v5g.json OK ['ff5603c24080345717643c721107e674c4e3cbbecc76ca549454443b81c2dc76']
one wrapper line, rc 0       OK 
entry host, rc               OK 
entry request                OK 
entry stdout                 OK 
PRERUN_IDENTITY CHECKS_PASS
```

放行 v4 最终文件名是 `release_v8_v4b.py`（审读之后另存，草稿 `release_v8_v4.py` 从未运行）。与 v3 的全部差别，供逐行读：

```diff
45,46c45,48
< ATTEMPT = 'records/watch_v8/release_attempt_0019.txt'
< SELF = 'code/watch_v8/release_v8_v3.py'
---
> ATTEMPT = 'records/watch_v8/release_attempt_0019_second.txt'
> SELF = 'code/watch_v8/release_v8_v4b.py'
> # v4 (ruling CL545 1.2): the second attempt; where the docstring above describes (b), the block at (b) below holds
> GATE, JUDGE = 'code/watch_v8/second_gate_v2.py', 'code/watch_v8/judge_five_v1.py'
153a156,160
>     # v4 precondition: a first attempt that stopped on (b) alone, and none of the three products
>     second = os.path.basename(run.rstrip('/'))[len('event2_'):]
>     rc, got, _ = child(py + [b + '/' + GATE, b, second, pins], run + '/children/second_gate', 120)
>     need('P the first attempt stopped on (b) alone', rc == 0 and text(got).rstrip('\n').endswith('SECOND_GATE CHECKS_PASS'),
>          text(got).strip().split('\n')[-1])
170c177
<     need('P the run directory names that poll', os.path.basename(run.rstrip('/')) == 'event_' + stamp, stamp)
---
>     need('P the run directory names that poll', os.path.basename(run.rstrip('/')) == 'event2_' + stamp, stamp)
212c219,220
<     later = []
---
>     # v4 (b), ruling CL544 section 1: nothing of 0019 and no driver_start after the line, and the five clauses
>     after, five = None, False
214,216c222,227
<         later = [x for x in events[events.index(line) + 1:] if ROW_0019.match(x)]
<     held.append(check('b the first 0019 row after that line is shell_start EXPECT',
<                       bool(later) and bool(EXPECT_START.match(later[0])), repr(later[:1])))
---
>         after = [x for x in events[events.index(line) + 1:] if re.match(r'^\S+ +0019 |^\S+ +driver_start(\s|$)', x)]
>         rc, got, _ = child(py + [b + '/' + JUDGE, '%s/records/watch_v8/query2_%s.txt' % (b, stamp), phb,
>                                  run + '/full_state.txt', line], run + '/children/judge_five', 120)
>         five = rc == 0 and lines_of(got)[-1:] == ['FIVE CHECKS_PASS']
>     held.append(check('b no driver_start and no 0019 row after that line', after == [], repr(after)))
>     held.append(check('b the five clauses hold (judge_five_v1)', five))
```

```text
M, R and end identical: True (6346 bytes)
block 1 replace v3 45-46 v4 45-48 OK
block 2 insert  v3 154-153 v4 156-160 OK
block 3 replace v3 170-170 v4 177-177 OK
block 4 replace v3 212-212 v4 219-220 OK
block 5 replace v3 214-216 v4 222-227 OK
V4_DIFF CHECKS_PASS
```

步骤脚本相对 v2：

```diff
2c2
< # CL447 watch v8: every command of RUNBOOK_v3, with literal paths and new output files (review: ruling-9..12, critic-01, -02).
---
> # CL447 watch v8: every command of RUNBOOK_v4b, with literal paths and new output files (review: ruling-9..12, critic-01, -02).
4,5c4,6
< #   start     <S of the release>                 first start and every restart
< #   poststart <S of the release> <S before this start> <v8 output>   checks on the first judged poll of this start
---
> #   second    <watch output> <S>                 CL545: the one query, then the one second attempt
> #   start     <S of the release | second:S>      first start and every restart
> #   poststart <S of the release | second:S> <S before this start> <v8 output>   checks on the first judged poll of this start
15c16
< PINS=$R/pins_v2.sha256
---
> PINS=$R/pins_v3.sha256
18a20,22
> NOW_PINS=$(sha256sum < "$PINS" | cut -d' ' -f1)
> grep -qxF "ENABLED $NOW_PINS" "$R/pins_v3.enabled" 2>/dev/null || { echo "STEP_REFUSED pins_v3 is not enabled"; exit 8; }
> rec() { case "$1" in second:*) echo "$R/event2_${1#second:}" ;; *) echo "$R/event_$1" ;; esac; }
24a29,35
> second)
>   W=${2:?}; S=${3:?}; G=$R/second_gate_$S.txt; Q=$R/query2_$S; OUT=$R/event2_$S.txt
>   for f in "$G" "$Q.txt" "$Q.err" "$OUT"; do [ -e "$f" ] && { echo "STEP_REFUSED $f exists"; exit 8; }; done
>   python -B "$C/second_gate_v2.py" "$B" "$S" "$PINS" > "$G" 2>&1 || { echo "SECOND_REFUSED before the query $G"; tail -1 "$G"; exit 1; }
>   python -B "$T5/cl131_post_seed2_tools/phase_b/ssh_log.py" 10.4.42.243 --script "$C/d243_write_to_expect_v2.sh" --timeout 120 > "$Q.txt" 2> "$Q.err"
>   python -B "$C/release_v8_v4b.py" "$B" "$T5" "$GITBASH" "$W" "$PINS" "$R/event2_$S" > "$OUT" 2>&1
>   RC=$?; echo "second rc=$RC $OUT"; tail -1 "$OUT"; exit $RC ;;
26c37,38
<   bash "$C/start_v8_v2.sh" "$B" "$R/event_${2:?}.txt" "$R/event_$2/release.sha256" "$PINS"; exit $? ;;
---
>   E=$(rec "${2:?}")
>   bash "$C/start_v8_v2.sh" "$B" "$E.txt" "$E/release.sha256" "$PINS"; exit $? ;;
28c40
<   REL=${2:?}; AFTER=${3:?}; W=${4:?}
---
>   E=$(rec "${2:?}"); AFTER=${3:?}; W=${4:?}
44c56
<   python -B "$C/check_start_v5.py" "$B" "$T5" "$PINS" "$R/event_$REL/release.sha256" "$R/event_$REL.txt" "$P" "$W" > "$R/poststart_${T}_check.txt" 2>&1
---
>   python -B "$C/check_start_v5.py" "$B" "$T5" "$PINS" "$E/release.sha256" "$E.txt" "$P" "$W" > "$R/poststart_${T}_check.txt" 2>&1
```

流程相对 v3：

```diff
1c1
< # CL447：0019 事件时照做的步骤 v3（取代 v2；v1、v2 都没有在事件上执行过）
---
> # CL447：0019 事件时照做的步骤 v4b（CL545；取代 v3、v4）
3c3,5
< 所有命令都在 Git Bash 里、以本任务目录为当前目录，只经 `bash code/watch_v8/steps_v8_v2.sh <步骤> …` 运行；脚本里写死了路径，输出一律是新文件。`S` 是轮次时间戳 `YYYYMMDDTHHMMSS`，`WOUT` 是那次后台任务的输出文件。`P0` 是**上一次做过 `receipts` 且没有 STOP 的那一轮**（起点 `20261123T005118`），不是“前一轮干净轮”：进度行恰在一轮的 tail 与 tar 之间写入时，只有这样比才不会漏。
---
> **只有 `records/watch_v8/pins_v3.enabled` 在 0019 的事件之前写下，本流程才有效。** 否则本流程不适用：照当前冻结的 `code/watch_v8/RUNBOOK_v2.md`、`code/watch_v8/steps_v8_v1.sh`、`records/watch_v8/pins.sha256` 做那一次放行，没有第 2a 步。只在从未按时启用、且没有任何放行尝试标记时，`STEP_REFUSED pins_v3 is not enabled` 才不算一次放行尝试、才退回冻结的那一套；已按时启用而摘要对不上：停下报告，不退回。事件之后不得再启用，事件之后写下的启用对 `release` 与 `second` 都无效。
> 
> 所有命令都在 Git Bash 里、以本任务目录为当前目录，只经 `bash code/watch_v8/steps_v8_v3b.sh <步骤> …` 运行；脚本里写死了路径，输出一律是新文件。`S` 是轮次时间戳 `YYYYMMDDTHHMMSS`，`WOUT` 是那次后台任务的输出文件。`P0` 是**上一次做过 `receipts` 且没有 STOP 的那一轮**（起点 `20261123T005118`），不是“前一轮干净轮”：进度行恰在一轮的 tail 与 tar 之间写入时，只有这样比才不会漏。
6c8,9
< 2. **末行不是 `RELEASE READY_TO_START`**（条件不成立、演练不符、没跑完都算）：不启动、不重跑、不补建、不修脚本，保存输出；仍做一次 `receipts <EVENT 的 S> <P0>`（只读本地），然后立即报告。适用说明 02 补充 01 的“修解析”不用在放行上：裁定第 2.3 条对它另有规定。
---
> 2a. **第一次只败在 (b)（CL544 第 1 节、CL545）：** 后台运行一次 `second <WOUT> <EVENT 轮的 S>`，等它自己结束。它先核前提，不成立就不查询；成立才只读查询 243 一次，再做一次第二次尝试。末行是 READY：照第 3 步，但 `start` 与 `poststart` 的放行参数都写 `second:<S>`。否则照第 2 步停下，不再查询、不再尝试。事件期间不写、不改任何脚本。
> 2. **末行不是 `RELEASE READY_TO_START`，且第 2a 步不适用或也没有 READY**（条件不成立、演练不符、没跑完都算）：不启动、不重跑、不补建、不修脚本，保存输出；仍做一次 `receipts <EVENT 的 S> <P0>`（只读本地），然后立即报告。适用说明 02 补充 01 的“修解析”不用在放行上：裁定第 2.3 条对它另有规定。
```

与裁定字面不同、需要你读到的四处：
1. **多了一个前提脚本 `second_gate_v2.py`。** CL544 要求前提成立才许查询，所以步骤在查询前运行它，放行 v4 在开头再运行同一个。它还要求：第一次用的是同一份 pins；启用早于 (a) 那一行（审读查出原稿没有落实期限）。
2. **放行 v4 的文档串仍写着 v3 的 (b) 与 `event_`。** 为守住差别范围没有改，只在差别处加了注释。
3. **REQUIRED 除自身名外没有改，** 新脚本必须被钉住这一项由前提脚本核。
4. **步骤脚本没有启用文件就拒绝一切步骤，** 以免在裁定之前被用上。

pins v3：

| 文件 | SHA-256 |
|---|---|
| `remote/watch_v3g_v7.sh` | `46161b703650f8472e4ba34f8070b93e4247730522c9929a0e3be8a80df261a6` |
| `remote/s_r25_state.sh` | `7ace3cc759da5ee42faff16e27444fbbdaa937acbe8acd2b482fd8d3423877d7` |
| `../cl131_post_seed2_tools/phase_b/ssh_log.py` | `a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2` |
| `records/s14/watch_ack_v3.txt` | `5731e1b62a32a77e028b1b770dc2100d444933c4d01b0af1d06a0fa92906428c` |
| `code/watch_flags_v2.py` | `440473398b1819ce06b2f750b2eb6f0c08bae528c3ea674f5dcc1715267782ee` |
| `code/watch_0013/relay_rate_v1.py` | `d78cfceef23e51cfdd95a6e4eab9feb00719907e1f27d0bbd2ca6a86a7e7b600` |
| `code/watch_v6/relay_cases_v1.py` | `15783205d53ca4d173ce77decd0e33af65007082c08311bfa75785969dd348ad` |
| `code/watch_v7/full_state_v1.py` | `d0b38825d921b71197a40118acc10c9048ee0ee1269528cef55e896e069f1d71` |
| `code/watch_v7/replay_wrapper_v2.py` | `8a373d09e44add5f52283336adbc495c8d617406c14bdf31e052f57422de6c05` |
| `code/wf_driver_v3g.py` | `476a5ba1050d1f3b241e3b02ca6b2f674b373ca55dbac034bfdb2af58f2ca186` |
| `deploy/wf_config_v5g.json` | `ff5603c24080345717643c721107e674c4e3cbbecc76ca549454443b81c2dc76` |
| `code/watch_0013/verify_receipt_v1.py` | `2f64d6b448521014f27d06bae128b77bf27c86b2dc5cc2de78859e2e5ac87130` |
| `code/s14/unpack_v1.py` | `b2a5be293e156b9860efef8e2dc189b9ee8d796fb915316922e0fefb04471f5f` |
| `code/cl471_rule_check.py` | `34b1c33d99477d38cfa42564712aa39914d5f8f49c33ab3f5b065c65c5f56ed8` |
| `../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md` | `39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146` |
| `code/watch_v8/check_receipts_v1.py` | `88aaafc04f8ed8a11e84f686a86e9df1183849de4d88ebd1c804fabaacf1bb34` |
| `code/watch_v8/release_v8_v2.py` | `d637fe798efe8fde0a4e3feec429fad20b40c783e410c87f2135c448bdb48882` |
| `code/watch_v8/start_gate_v1.py` | `369b5e217136730a194255357593675ac64ac8303ecf401540639f77336bbf52` |
| `code/watch_v8/start_v8_v2.sh` | `a9e1d22796f12ad0c0dba547516dc0f893b34d98339ad4fe2fd05681435e9b6b` |
| `code/watch_v8/steps_v8_v1.sh` | `a6fb749e023f5e80b756f9247866a168fc527cb47827f4b31d2935a38c3fc9fb` |
| `code/watch_v8/check_start_v4.py` | `4f9956f90aa4b171fc14d193cb8bd9bc687056cc4705a61c6f42c205c77800ee` |
| `code/watch_v8/first_poll_v3.py` | `e901e7fcded3dd2736f38e8fd14747f2b8e2ef8d1e26430c6990a9497ed99ed4` |
| `code/watch_v8/f243_receipt_0020_v1.sh` | `fef883a48418bde58d2b6a2631e118efc20cfbc41a56e9c703a9cfbb8337712f` |
| `code/watch_v8/RUNBOOK_v2.md` | `571496af8bf7814e5a2865f7828144cb6c174b4d844500b12b69f58be006d49a` |
| `code/watch_v8/check_receipts_v2.py` | `21ee8979db97852a7a35a5721f8c315283d79df29ebee22642aac6ff53a794da` |
| `code/watch_v8/check_start_v5.py` | `9c6018850f00203170b9cc6e4b09ee9ca9b6c869eb37b5ecc8d0b23412b45132` |
| `code/watch_v8/steps_v8_v2.sh` | `97fad76e0e953fc48c106d8dd24b33495ea82b8c7064caae08721b1321252ee9` |
| `code/watch_v8/release_v8_v3.py` | `1d41a3902c76764bd88d5e579711ebba3d1ecdc958463d10444bcafd390ee809` |
| `code/watch_v8/RUNBOOK_v3.md` | `3aafe51545e0d3399062ee36483ebda28ae28335ebc296febd9cc8614f079cce` |
| `code/watch_v8/judge_five_v1.py` | `a7e47a5f1fc9a7e85f0fadb62a8602b0f071d7149cd0033d45830257ae865309` |
| `code/watch_v8/second_gate_v2.py` | `cc3276d4f0d85e46b94250b4b8f915b231ee3ddac6faccec800908ef2a475248` |
| `code/watch_v8/release_v8_v4b.py` | `18803e9fc0ce50e8fd6dda559bdd7d3b11041d41c7c6bb29e5b4a1be629f9a32` |
| `code/watch_v8/steps_v8_v3b.sh` | `b51f1015053279f8b5b3e67f8b4c4511fa188de87039f0c30cca94c1612ee47b` |
| `code/watch_v8/RUNBOOK_v4b.md` | `7672774a183d92a5c458b380d0417ead2081bac2102017d7d2b89405f759e957` |
| `code/watch_v8/d243_write_to_expect_v2.sh` | `e724c43f46ca92ba4466f32b3b1fef6b9b3f5b19e57a236aaf53d8a20a1b4ffe` |
| `code/watch_v8/enable_pins_v3_v1.py` | `ce1b3120e8f9de0e811afd7eea725e5a606bdf4c4b501854a29d9fbfa8076452` |

## 3. 测试（一次；预期在运行前写在 `test_second_v2.py` 里）

| 裁定的一条 | 用例 |
|---|---|
| 只因 (b) 停下，五项成立：READY，演练 6 例 | N01、N02 |
| 五项逐一不成立：STOP，无产物 | N03；N04–N06；N07–N09、N35；N10；N11、N34 |
| 第一次因 (a) 或 (c) 停下：拒绝 | N15–N18（P 停下：N19；第一次已 READY：N20） |
| 没有第一次的记录：拒绝 | N21、N28 |
| 跑过之后再跑：拒绝 | N26、N27 |
| 那一行之后有 `driver_start` 或 0019 的行：拒绝 | N22、N23、N41 |
| 没有绑定到 rc 0 的记录：拒绝 | N12–N14、N33 |
| 启动闸接受第二次的真实输出；原有各例不变 | N29、N30；T、R、S、C 共 58 例 |
| 真实预跑上五项不全成立 | N31 |
| 另加：期限、未启用、pins、产物、最新一轮、演练失败 | N32、N25、N38–N40、N24、N36、N37 |

```text
SCOPE pins bc7a4d8149e8b2c58449c258e6a13f47895742b6da1b2246ece79328d77fbf04, 36 files; poll state_20261123T012129
T01_all_hold_trailer         OK exit=0 
T02_no_trailer               OK exit=0 
T03_other_trailing_line      OK exit=1 
T04_trailer_other_code       OK exit=1 
T05_lock_wait                OK exit=1 
T06_expect_only_before       OK exit=1 
T07_other_batch_expect       OK exit=1 
T08_second_write             OK exit=1 
T09_second_alert             OK exit=1 
T10_other_batch_write        OK exit=1 
T11_only_other_batch         OK exit=1 
T12_write_rc_2               OK exit=1 
T13_write_killed             OK exit=1 
T14_driver_absent            OK exit=1 
T15_driver_elsewhere         OK exit=1 
T16_other_config             OK exit=1 
T17_other_config_sha         OK exit=1 
T18_relay_chunk              OK exit=1 
T19_exit_2                   OK exit=1 
T20_not_newest               OK exit=1 
T21_text_byte                OK exit=1 
T22_entry_byte               OK exit=1 
T23_b64_other                OK exit=1 
T24_meta_rc                  OK exit=1 
T25_source_rc                OK exit=1 
T26_two_events               OK exit=1 
T27_pin_differs              OK exit=1 
T28_pin_missing              OK exit=1 
T29_flags_differ             OK exit=1 
T30_printed_differs          OK exit=1 
T31_v8_exists                OK exit=1 
T32_ack_exists               OK exit=1 
T33_diff_exists              OK exit=1 
T34_earlier_attempt          OK exit=1 
T35_reported_unknown         OK exit=1 
T36_reported_known           OK exit=0 
T37_bash_relative            OK exit=1 
T38_rehearsal_fails          OK exit=1 
T39_wrong_stamp              OK exit=1 
R01_same_stamp_again         OK exit=8 
R02_second_attempt           OK exit=1 
S01_real_release_output      OK exit=0 
S02_no_record                OK exit=8 
S03_not_ready                OK exit=8 
S04_v8_byte                  OK exit=8 
S05_diff_byte                OK exit=8 
S06_ack_byte                 OK exit=8 
S07_list_other               OK exit=8 
S08_list_bak                 OK exit=8 
S09_pinned_file              OK exit=8 
S10_pins_file                OK exit=8 
S11_receipt_stop             OK exit=8 
S12_failed_rehearsal         OK exit=8 
C01_not_ready_yet            OK  
C02_second_instance          OK START_REFUSED a watch of this directory is already running: ['34048'] 
C03_poststart                OK STOP ['38948:v7', '38488:v7', '16228:v7', '34048:v8'] 
C04_exit_line                OK  
C05_first_poll_exit_3        OK  
N01_five_hold                OK exit=0 query=True 
N02_lock_taken_since         OK exit=0 query=True 
N03_clause1                  OK exit=1 query=True 
N04_clause2_time             OK exit=1 query=True 
N05_clause2_rc               OK exit=1 query=True 
N06_clause2_two              OK exit=1 query=True 
N07_clause3_false            OK exit=1 query=True 
N08_clause3_attempt          OK exit=1 query=True 
N09_clause3_absent           OK exit=1 query=True 
N10_clause4                  OK exit=1 query=True 
N11_clause5                  OK exit=1 query=True 
N12_rc_255                   OK exit=1 query=True 
N13_other_request            OK exit=1 query=True 
N14_output_not_entry         OK exit=1 query=True 
N15_first_a_and_b            OK exit=1 query=False 
N16_first_a_only             OK exit=1 query=False 
N17_first_a_relay            OK exit=1 query=False 
N18_first_c                  OK exit=1 query=False 
N19_first_p                  OK exit=1 query=False 
N20_first_was_ready          OK exit=1 query=False 
N21_no_first                 OK exit=1 query=False 
N22_driver_start             OK exit=1 query=False 
N23_row_0019_after           OK exit=1 query=False 
N24_product_exists           OK exit=1 query=False 
N25_not_enabled              OK exit=8 query=False 
N32_enabled_late             OK exit=1 query=False 
N33_other_host               OK exit=1 query=True 
N34_two_drivers              OK exit=1 query=True 
N35_row_before_accept        OK exit=1 query=True 
N36_newer_poll               OK exit=1 query=True 
N37_rehearsal_fails          OK exit=1 query=True 
N26_again_after_ready        OK  
N27_again_after_stop         OK  
N28_release_alone_no_first   OK  
N38_diag_differs             OK  
N39_pinned_differs           OK  
N40_first_other_pins         OK  
N41_release_alone_driver_start OK  
N29_start_second             OK  
N30_poststart_second         OK  
N31_real_prerun              OK exit=1 
PREP_TEST PASS cases=99 bad=0
window 2026-11-23T02:01:21+08:00 .. 2026-11-23T02:12:44+08:00; calls with the state script: 0; other calls (other scripts): 11
NO_SSH_CHECK CHECKS_PASS
E1 frozen    OK files=6 []
E1 pins      OK files=36 []
E2 records/watch_0019/watch_ack_v4.txt                OK absent
E2 remote/watch_v3g_v8.sh                             OK absent
E2 records/watch_0019/watch_v8.diff                   OK absent
E2 records/watch_v8/release_attempt_0019.txt          OK absent
E2 records/watch_0019                                 OK absent
E3 real release records OK []
AFTER_TEST CHECKS_PASS
```

没有测到：
- 真实的一次 SSH 查询经过步骤脚本（测试里是原版包装器吃存下的字节；预跑是直接经包装器发的）。
- 第二次尝试里 (a)、(c) 各自再失败一次：替身里不改写文件就造不出来，这两段由逐字节未变保证，P 一项有 N36。
- v4 那 15 例（等裁定）。
- 另一会话同时调用包装器时的编号相撞：届时输出绑不上记录，按“停下”处理。

替身进程的命令行只有 `…/records/watch_v8/t5/…/watch_substitute.sh` 与同目录下名为 `watch_v3g_v8.sh` 的桩，只在本机。

## 4. 两次只读代理工作（用户已许可）

- CL544 的运行前推演：3 个代理，约 55.8 万 token，18 条全部被反驳方确认（`records/watch_cl544/trace_table.txt`、`trace_verdicts.txt`）。
- CL545 的一轮审读：4 个代理，约 71.6 万 token，8 条确认，合并为 5 个缺陷（1 主要、4 次要；我在过程消息里说成 2 主要、4 次要，数错了），全部在测试前改成新文件（`records/watch_cl545/review_table.txt`、`review_verdicts.txt`）。
- 范围由脚本核过：只用 Read、Grep、结构化输出，路径都在清单内（`records/watch_cl544/trace_agents.txt`、`records/watch_cl545/review_agents.txt`）。提示带第 13 条原文。

| 意见 | 事实与处理 | 被否掉的做法 |
|---|---|---|
| logic-1、procedure-01 | 期限没有落实：前提脚本核启用时间，启用只经脚本 | 只写进流程：拦不住晚启用 |
| procedure-02 | 未启用时没有退路：流程写明退回冻结的一套及其边界 | 当作一次停下：会白丢合法的第一次放行 |
| logic-2、test-refuse-reason-not-asserted、procedure-03、test-n16-not-a-only | 拒绝用例会因别的原因通过：逐例核前提脚本那一行，N16 改成只有 (a) 不成立 | 只核退出码 |
| test-n31-missing-item-counts-as-ok | 缺项会算通过：缺一项即不符 | 只核退出码 |
| ruling1-01 至 ruling1-11、test-04 | 针对缺分支与已撤回的提案：由 CL545 与上面的前提脚本、用例接住 | 照那份提案生成 |
| test-01 | 第 529 行：第 1 节请裁定 | 换工作目录或套一层脚本绕过 |
| test-02、test-05、test-07 | Q07、Q05、C05 会因别的原因通过：如实列出，不当作那三点的证据 | 现在改预期：要先报 |
| test-03 | 回执核对不拿回执与进度行对批次、尝试号、摘要：每次回执核对之后另跑 `check_receipt_rows_v1.py`；已取回的 9 份重推全部对得上（0001–0009、0020 不在内） | 改被钉住的脚本：未获批 |
| test-06 | 带取回文件时 `passed_total` 会算进未核的行：不用它报“20/20” | 同上 |

```text
train-s02-batch-0010 attempt-1 OK   PASS e02a3aed00a8a782
train-s02-batch-0011 attempt-1 OK   FAILED 969e2a062c1d101d
train-s02-batch-0011 attempt-2 OK   FAILED 8206cfcca1d9c2a5
train-s02-batch-0011 attempt-3 OK   PASS 56ca7227927cd0b0
train-s02-batch-0012 attempt-1 OK   PASS 28b5d5b9b695fabf
train-s02-batch-0013 attempt-1 OK   PASS 6f87dbda7467dcf4
train-s02-batch-0014 attempt-1 OK   PASS 286bc3a14baa76d2
train-s02-batch-0015 attempt-1 OK   PASS d5e81b5cc446a65f
train-s02-batch-0016 attempt-1 OK   PASS 4ee58923e3f61b46
RECEIPT_ROWS CHECKS_PASS receipts=9
```

## 5. 破坏性命令扫描

范围自上一次交付的最终扫描起（2026-11-22T17:26:55Z），含两次共 7 个代理。第 9 条那次违规已按 CL544 第 3 节登记；本轮测试只新建文件。

- **本轮没有删除、移动、信号，也没有原地改写。** REMOVE 1：补充 14 的旧生成器文本，没有运行。SIGNAL 3：驱动 v3g 源码里的注释与文档串。
- OVERWRITE_FORM 5：已登记的 `test_release_v2.py`（本轮没有运行）与生成器里被替换掉的那段旧文本。
- APPEND 6：三次会话记忆的追加；一次是 `sed` 匹配 `>> ` 的文字；两条是脚本源码文本。
- REDIRECT 20：都是脚本注释里的 `<…>` 用法说明。NO_RESULT 1：正在运行扫描的那次调用。
- 已绑定程序读的位置：预跑的诊断脚本读本任务在 243 上的两个文件、驱动日志与进程表；扫描读本会话自己的记录与其子代理记录。

```text
CL447 destructive-command scan (discipline v3, rule 12)
script_sha256 ab541aef4344a1d7a50231c31c1726ab9aa116a0e77df92f7abcab09de73aba4
scope: tool calls after the previous delivery (start given as 'since:2026-11-22T17:26:55.000Z', first record used 2026-11-22T17:26:48.363Z)
tool calls scanned: 260, 2026-11-22T17:27:00.812Z .. 2026-11-22T17:53:17.746Z
by tool: {'Bash': 29, 'mcp__ccd_turn__wrap_up': 2, 'mcp__ccd_turn__update_plan': 9, 'Write': 10, 'Workflow': 2, 'Read': 184, 'Grep': 17, 'StructuredOutput': 7}
subagent transcripts with entries after the marker: 7; their tool calls: {'agent-a4e919422e93927bc.jsonl': 33, 'agent-a7c9aff716427c05f.jsonl': 25, 'agent-a8b48789d4f871398.jsonl': 25, 'agent-a9ca2bbd7dbae1e5a.jsonl': 25, 'agent-aa30c85a8a8add149.jsonl': 35, 'agent-aa97ebc2aab064917.jsonl': 31, 'agent-afbe23028b6468b77.jsonl': 34}
script files scanned: 119; named in a call but absent locally: []
hits: {'APPEND': 6, 'NO_RESULT_RECORDED': 1, 'OVERWRITE_FORM': 5, 'REDIRECT_WITHOUT_NOCLOBBER': 20, 'REMOVE': 1, 'SIGNAL': 3, 'WRITE_NEW_FILE': 10}
REMOVE: 1
MOVE: 0
SIGNAL: 3
earlier delivered files re-hashed: 1392; changed or absent: 0 []
APPEND                      call 1 2026-11-22T17:27:00.812Z Bash line:6 | cat >> "$M/cl447-wayformer-h5-build-in-progress.md" <<'EOF'
APPEND                      call 1 2026-11-22T17:27:00.812Z Bash line:15 | cat >> "$M/MEMORY.md" <<'EOF'
WRITE_NEW_FILE              call 12 2026-11-22T17:35:11.633Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\diag_test_v4_before_run_v1.py
WRITE_NEW_FILE              call 14 2026-11-22T17:35:39.062Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\PROPOSAL_SECOND_ATTEMPT_v1.md
APPEND                      call 17 2026-11-22T17:36:15.358Z Bash line:2 | cat >> "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/cl447-wayformer-h5-build-in-progress.md" <<'EOF'
WRITE_NEW_FILE              call 25 2026-11-22T17:40:46.222Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\judge_five_v1.py
WRITE_NEW_FILE              call 26 2026-11-22T17:41:04.964Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\second_gate_v1.py
WRITE_NEW_FILE              call 27 2026-11-22T17:41:31.233Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\make_second_v1.py
WRITE_NEW_FILE              call 28 2026-11-22T17:42:22.866Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\make_test_second_v1.py
WRITE_NEW_FILE              call 33 2026-11-22T17:44:23.515Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\check_receipt_rows_v1.py
WRITE_NEW_FILE              call 39 2026-11-22T17:59:24.537Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\make_second_v2.py
APPEND                      call 40 2026-11-22T17:59:27.436Z Bash line:7 | python -B /d/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v8/show_findings_v1.py "$D/journal.jsonl" | sed -n '/^>> /,$p'
WRITE_NEW_FILE              call 42 2026-11-22T18:00:47.211Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\enable_pins_v3_v1.py
WRITE_NEW_FILE              call 51 2026-11-22T18:13:48.893Z Write | D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\code\watch_v8\report_body_cl545_v1.md
NO_RESULT_RECORDED          call 52 2026-11-22T18:13:53.795Z Bash | {"command": "cd /d/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build\nset -C\nC=code/watch_v8\nR=records/watch_cl545\nsed \"s/'SHA256SUMS_0016_PASS_20261122_2353.txt'):  #/'SHA256SUMS_0016_PASS_2
APPEND                      script code/s14/append_access_log_v1.py:26 | with open(log, 'ab') as f:
REMOVE                      script code/s14/gen_delete_for_review_v1.py:39 | rm -rf --one-file-system @PATH@
OVERWRITE_FORM              script code/watch_v8/make_test_v3.py:32 | with open(p, 'r+b') as f:
OVERWRITE_FORM              script code/watch_v8/make_test_v3.py:35 | f.truncate()
OVERWRITE_FORM              script code/watch_v8/make_test_v3.py:122 | for gone in ('replace_file(', "'r+b'", '.truncate('):
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/start_v8_v1.sh:4 | # The last line "exit <n>" is the watch's exit code, as with v7.  Refusal: exit 8.
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/start_v8_v2.sh:5 | # "exit <n>" is the watch's exit code, as with v7 (a task trailer line may follow it).  Refusal: exit 8, no "exit" line.
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v1.sh:3 | #   release   <watch output> <S>                 the one release attempt for EVENT poll S
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v1.sh:4 | #   start     <S of the release>                 first start and every restart
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v1.sh:5 | #   poststart <S of the release> <S before this start> <v8 output>   checks on the first judged poll of this start
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v1.sh:7 | #   exit2     <S>                                the two judgements the watch skips at DRIVER_GONE
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v2.sh:3 | #   release   <watch output> <S>                 the one release attempt for EVENT poll S
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v2.sh:4 | #   start     <S of the release>                 first start and every restart
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v2.sh:5 | #   poststart <S of the release> <S before this start> <v8 output>   checks on the first judged poll of this start
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v2.sh:7 | #   exit2     <S>                                the two judgements the watch skips at DRIVER_GONE
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3.sh:3 | #   release   <watch output> <S>                 the one release attempt for EVENT poll S
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3.sh:4 | #   second    <watch output> <S>                 CL545: the one query, then the one second attempt
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3.sh:5 | #   start     <S of the release | second:S>      first start and every restart
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3.sh:6 | #   poststart <S of the release | second:S> <S before this start> <v8 output>   checks on the first judged poll of this start
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3.sh:8 | #   exit2     <S>                                the two judgements the watch skips at DRIVER_GONE
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3b.sh:3 | #   release   <watch output> <S>                 the one release attempt for EVENT poll S
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3b.sh:4 | #   second    <watch output> <S>                 CL545: the one query, then the one second attempt
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3b.sh:5 | #   start     <S of the release | second:S>      first start and every restart
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3b.sh:6 | #   poststart <S of the release | second:S> <S before this start> <v8 output>   checks on the first judged poll of this start
REDIRECT_WITHOUT_NOCLOBBER  script code/watch_v8/steps_v8_v3b.sh:8 | #   exit2     <S>                                the two judgements the watch skips at DRIVER_GONE
OVERWRITE_FORM              script code/watch_v8/test_release_v2.py:125 | with open(p, 'r+b') as f:
OVERWRITE_FORM              script code/watch_v8/test_release_v2.py:128 | f.truncate()
SIGNAL                      script code/wf_driver_v3g.py:25 | v3f (supplement 09): on each external kill a memory snapshot is written; 1st kill -> retry, 2nd -> lanes file set to 1 and
APPEND                      script code/wf_driver_v3g.py:87 | with open(path, 'a', encoding='utf-8') as handle:
SIGNAL                      script code/wf_driver_v3g.py:480 | """Memory state right after an external kill is detected: our processes' RSS, swap, every CL447 scope's memory."""
SIGNAL                      script code/wf_driver_v3g.py:590 | # v3f (supplement 09): snapshot memory at detection; 1st kill -> retry; 2nd -> one lane, wait until
```
