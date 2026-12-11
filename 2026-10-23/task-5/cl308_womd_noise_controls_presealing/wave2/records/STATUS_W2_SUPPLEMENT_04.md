# CL308 第二波补充 04：交付记录

写于 2026-11-22 17:12:18（+08:00，脚本读时钟）。

1. **第 1、3 项：** 收到，`ACCEPT_20261006.json` 一项结案；v2 的十二条照旧。
2. **第 2 项：** 供报告原样收入的一句已写入 `REPORT_NOTE_SEALED_SSH_LOG.md`（`04522f195d764dffb356d1a1c9f08f007b5ea36372b88066e743d2d296d9f4f5`）。没有恢复或改动已封存的日志。报告本身在接收完成后才写。
3. **第 4 项：** 2026-11-22T17:11:40（SSH #1562）启动器进程 445757 在等待，`DECISION.json` 与 `plan_W2B.txt` 都不存在；K 有 18 行完成记录，K 到 pin check 六个阶段都还没有回执。本机只读监视在运行（`S04_WATCHER_STATE_OUTPUT.txt`）。

## 破坏性命令扫描（纪律 v2 第 12 条）

范围：2026-11-22T08:52:20.126Z 至 2026-11-22T09:11:51.671Z（UTC）的 20 次工具调用，起点是上次交付所附扫描的终点；另扫命令点名的脚本与所调包装器的内容。不含本次扫描之后生成本记录与收尾读取的调用。

- shell 命令里的 `rm`、`mv`、覆盖写、`kill`：0 处。
- 脚本内容里的命中：拒绝规则与说明文字、`run_check.sh` 的不覆盖重定向、SSH 调用日志的追加与每次调用新目录里的写入。
- 对已交付文件与核对脚本：重算 74 个登记摘要，0 个不同。未登记在这些清单里的文件没有比。

原样输出（`COMMAND_SCAN_S04_OUTPUT.txt`）：

````text
script ../supp04/scan_commands_04.py sha256 before 2f79927c10ccb14278156387e14bd1e3905189c2658a5b3ada632e64a4c22cfa
runner sha256 5ce01e6c6811fce6c611dfc841c47e14871324622748af76e780fe31f86669b6
start 2026-11-22 17:11:54 +0800
===== output
window 2026-11-22T08:52:20.126Z to 2026-11-22T09:11:51.671Z tool calls 20 {'Bash': 8, 'Write': 6, 'mcp__ccd_turn__wrap_up': 1, 'Read': 1, 'mcp__ccd_turn__update_plan': 4}
## 1 shell commands scanned 8
## 2 script files scanned 13
# cl308_womd_noise_controls_presealing/wave2/ssh/run_ssh.py aaf8019e8df54031b00e5e02f317a40745d2a4022fc56e8db197d815962a06e5
   OVERWRITE | with open(REC, 'a', encoding='utf-8') as f:
# cl308_womd_noise_controls_presealing/wave2/ssh/s78_w2_watch.template.sh 0c672274edec2c4905d5f587bb03df572307b7b475d14b3613cefa3c331b3681
# cl308_womd_noise_controls_presealing/wave2/supp03/make_member_record_02.py a0585e7e4397ff3de870f98897f2ff9187c3eb7af264c5b74ef4b20790737e3c
   OVERWRITE | 1:OVERWRITE.  The final scan counts 4; the fourth is the text 'no sed -i' inside an appended memory line, not a command.
   OVERWRITE | a. the number is the count of matched lines that begin with the command `sed -i`, and the text match is named;
   OVERWRITE | ("sed=cnt.get('1:OVERWRITE', 0)", "sed=len(re.findall(r'^\\S+ OVERWRITE\\S* \\| sed -i', scan, re.M))"),
   OVERWRITE | ("此后不再这样写。", "此后不再这样写。扫描另命中 1 处同类文字：16:52:01 追加的记忆索引里写着“no sed -i”，不是命令。"),
# cl308_womd_noise_controls_presealing/wave2/supp03/run_check.sh 5ce01e6c6811fce6c611dfc841c47e14871324622748af76e780fe31f86669b6
   REDIRECT | } > "$OUT" 2>&1
# cl308_womd_noise_controls_presealing/wave2/supp03/s79_member_stat.remote.sh 554f588bc37f075ae2ae3ac599365382f179230ee722665826d3abad643fd072
# cl308_womd_noise_controls_presealing/wave2/supp03/scan_commands.py bd29f96760f346c8de70de8d42488392dd8f97efac468a0a68dc666487572028
# cl308_womd_noise_controls_presealing/wave2/supp03/state_now.py eb58ed4bab2bd88f6ee5068b9dbb57def1979c8e61bc76099e366f97c3243549
# cl308_womd_noise_controls_presealing/wave2/supp03/verify_delivery.sh da753a1351ecbd3443ae3e8e18d228fe3f7e6e9225710c5c0df237f6c4247d64
# cl308_womd_noise_controls_presealing/wave2/supp04/make_sealed_log_note.py d5b017760bd30623af0ecd6d8c6cbbd12797a81f0c8cf2587742161fe272e9ae
# cl308_womd_noise_controls_presealing/wave2/supp04/scan_commands_04.py 2f79927c10ccb14278156387e14bd1e3905189c2658a5b3ada632e64a4c22cfa
  (this scanner: its own patterns are not printed again)
# cl308_womd_noise_controls_presealing/wave2/supp04/verify_prompt.py 8377c76d380495a90b2f762a27592e48a42a72a897e428f0679e55eec47a8033
# cl308_womd_noise_controls_presealing/wave2/supp04/watcher_state.sh 28f7808bd9bc8a7e133fe52df60983d86ac95417facfe9934b1a822f941cced6
# cl131_post_seed2_tools/phase_b/ssh_log.py a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
   DELETE+KILL | Refuses sudo / kill / pkill / killall / reboot / systemctl / nvidia-smi admin flags and any rm outside the CL131 dirs.
   KILL | ap.add_argument('--allow-term-own', action='store_true', help='permit only `kill -TERM "$p"` (own process, user-approved)')
   KILL | checked = re.sub(r'kill -TERM "\$p"', '', text) if a.allow_term_own else text
   DELETE | print('REFUSED: rm outside CL131 dirs: %s' % m); return 2
   OVERWRITE | (d / 'request.txt').write_text(text, encoding='utf-8')
   OVERWRITE | (d / 'stdout.txt').write_bytes(so); (d / 'stderr.txt').write_bytes(se)
   OVERWRITE | (d / 'meta.json').write_text(json.dumps(meta, indent=1), encoding='utf-8')
   OVERWRITE | with open(LOG / 'index.jsonl', 'a', encoding='utf-8') as f:
## 3 Write / Edit calls 6
2026-11-22T08:52:34.824Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\supp03\make_member_record_02.py
2026-11-22T08:52:46.997Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\supp03\verify_delivery.sh
2026-11-22T09:10:38.174Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\supp04\verify_prompt.py
2026-11-22T09:11:20.604Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\supp04\make_sealed_log_note.py
2026-11-22T09:11:23.924Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\supp04\watcher_state.sh
2026-11-22T09:11:29.079Z Write created D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\supp04\scan_commands_04.py
## 4 tools that can stop work 0
## 5 sealed wave-1 call log, lines ending inside the window
## 6 digests recorded at delivery or before a run, recomputed
   SHA256SUMS_CL308_W2_SUPPLEMENT_01.txt compared 44 different []
   SHA256SUMS_CL308_W2_SUPPLEMENT_03.txt compared 20 different []
   EXTRACT_DRILL_PRE_RUN.sha256 compared 1 different []
   PLAN_LINE7_NOTE_PRE_RUN.sha256 compared 1 different []
   RECOVER_DIGEST_AUDIT_PRE_RUN.sha256 compared 1 different []
   S75_PRE_RUN.sha256 compared 1 different []
   S77_PRE_RUN.sha256 compared 1 different []
   SCAN_TRANSCRIPT_02_PRE_RUN.sha256 compared 1 different []
   SCAN_TRANSCRIPT_PRE_RUN.sha256 compared 1 different []
   STATUS_S01_PRE_RUN.sha256 compared 1 different []
   WATCH_PRE_RUN.sha256 compared 2 different []
## counts {"2:DELETE": 2, "2:KILL": 3, "2:OVERWRITE": 9, "2:REDIRECT": 1, "3:created": 6, "6:compared": 74, "6:different": 0}
===== end rc 0 2026-11-22 17:11:54 +0800
script sha256 after 2f79927c10ccb14278156387e14bd1e3905189c2658a5b3ada632e64a4c22cfa
````
