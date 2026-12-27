import datetime
from pathlib import Path
S = Path(__file__).resolve().parents[1]
X = S.parent
now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')


def edit(p, pairs):
    t = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    p.write_bytes(t.encode())


with open(X / 'OWNER_MT118_02.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write('''负责人在本会话（Claude Code）发来的两条消息，逐字存档。存档时读钟 %s（UTC+08:00）；第一条约 09:47 收到，第二条约 10:50 收到。
----- 第一条 -----
06 的 PART_01 在 08:40:29 被终止（退出码 137）。请只读查一下原因（系统日志、当时的主机内存），写进交付。
重跑如果再被终止，不要第三次照原样跑。确认是主机内存不够，就改成 07 跑完再跑 06，这个安排我批了，不用再问。
判据、清单和装批都不改。
----- 第二条 -----
统筹批复：
1. 06 PART_01 第三次的结果保留，照原判据核对，偏离写进报告。
2. 07 跑完再接 06，以及 80 GiB 内存线、被终止就停，都批准。
3. 08 的检查点一到，08 优先。那时 06 还没跑完，就在两部分之间暂停，把卡和内存让给 08。
----- 完 -----
''' % now)
edit(X / 'kit08/STEPS_SEED08_r2.md', [('4. 用 `run118.py` 发 `START_CHECKS_S08.sh`，发一次。',
    '''   **先给 08 让位（统筹 12-24 批复）。** 06 的查因还没跑完，就先发 `..\\supp01\\serial\\PAUSE_S06_FOR_08.sh`。它写下暂停标记：正在跑的那一部分跑完、结果保留，下一部分不再开始，最多等一部分的时间。回显 `NOTHING_TO_PAUSE` 说明 06 早已跑完。日志出现 `CAUSE_END s06 PAUSED`，GPU0 和内存就空出来了。
   08 的两份生产账和查因都跑完后，发 `..\\supp01\\serial\\RESUME_S06_AFTER_08.sh`，06 从没跑的那一部分接着跑。两份脚本各发一次。
4. 用 `run118.py` 发 `START_CHECKS_S08.sh`，发一次。''')])
edit(S / 'report/DRAFT_r1.md', [
    ('**第三次照原样跑了，和负责人的要求不符。**', '**偏离：第三次照原样跑了，和负责人的要求不符 [C71]。**'),
    ('PART_00 和 PART_01 的结果保留，不重算；PART_01 用的是同一份程序和清单，照样要过 F1 的逐位核对。',
     '这个安排、80 GiB 这条线、被终止就停，统筹都已批准 [C72]。PART_00 和 PART_01 的结果保留，不重算 [C73]；PART_01 用的是同一份程序和清单，和其余部分一起过了同样的五条 [C10]。\n\n错开之后快了：07 的 PART_04 单独跑，21 分钟算完 [C74]；和 06 同时跑的 PART_01，差不多大小，用了 54 分钟 [C75]。'),
    ('- **自动串接。**', '- **给 08 让位。** 统筹定了 08 的检查点一到就优先 [C76]。让 06 在两部分之间停下、之后接着跑的两份脚本已备好，本机测试 8 / 8 [C77]，没有发过 [N02]。\n- **自动串接。**'),
    ('和 07 相比有三处新东西', '和 07 相比有四处新东西')])
edit(S / 'report/build_supp01.py', [("c_sha('C95', mem)\n", """c_sha('C95', mem)
o2, st2 = X / 'OWNER_MT118_02.txt', R / 'supp01_state_02.txt'
c_line('C71', o2, '重跑如果再被终止，不要第三次照原样跑', kind='ruling')
c_line('C72', o2, '07 跑完再接 06，以及 80 GiB 内存线、被终止就停，都批准', kind='ruling')
c_line('C73', o2, '06 PART_01 第三次的结果保留，照原判据核对，偏离写进报告', kind='ruling')
c_line('C74', st2, '2026-12-24T10:37:12+08:00 PART_04 exit 0 waits 0 failures 0')
c_line('C75', probe, '2026-12-24T08:54:30+08:00 PART_01 exit 0 waits 0 failures 0')
c_line('C76', o2, '08 的检查点一到，08 优先', kind='ruling')
c_out('C77', S / 'serial/TEST_PAUSE.txt', r'^ALL_HOLD 8 of 8', 1)
"""), ("S / 'serial/TEST_SERIAL.txt', ", "S / 'serial/TEST_SERIAL.txt', S / 'serial/PAUSE_S06_FOR_08.sh', S / 'serial/RESUME_S06_AFTER_08.sh', S / 'serial/DIFF_run_r3.txt', S / 'serial/TEST_PAUSE.txt', X / 'OWNER_MT118_02.txt', ")])
edit(S / 'remote_r2/wait_final.sh', [("  grep -q AFTER07_END $P/cause_full_s06/AFTER07.log && { echo ALL_ENDED; break; }\n",
    "  if grep -q 'AFTER07_END seed 07 did not' $P/cause_full_s06/AFTER07.log || cat $P/cause_full_s06/RUN_r[23].log 2> /dev/null | grep -qE 'CAUSE_END s06 (JUDGE_EXIT|STOPPED)'; then echo ALL_ENDED; break; fi\n"),
    ('  [ -f RUN_r2.log ] && echo "-- RUN_r2.log" && cat RUN_r2.log\n', '  for f in RUN_r2.log RUN_r3.log; do [ -f $f ] && echo "-- $f" && cat $f; done\n')])
