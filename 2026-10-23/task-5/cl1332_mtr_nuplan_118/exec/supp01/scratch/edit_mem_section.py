from pathlib import Path
S = Path(__file__).resolve().parents[1]
d = S / 'report/DRAFT_r1.md'
t = d.read_text(encoding='utf-8')
new = '''## 06 的 PART_01 为什么被终止

|第几次|起|止|结果|
|---|---|---|---|
|1|08:00:18|08:40:29|退出码 137 [C80]|
|2|08:41:29|09:23:45|退出码 137 [C81]|
@THIRD_ROW@

**第三次是我的脚本自动起的，违反了“不要第三次照原样跑”。** 旧脚本遇到出错最多自动重跑三次，09:24:45 起第三次时没有人拦 [C82]。@THIRD_END@

**原因判断：主机内存不够。** 依据：

- 118 主机内存 125 GiB，2 GiB 交换空间只剩 64 kB [C83][C84]。
- 08:52 时，07 一个进程占 64 GiB [C85]。两颗同时跑，合起来会超过主机内存。
- 我这个账号的内存用量峰值到过 108.5 GiB，内核记着账号下因内存不足终止了 2 个进程 [C86][C87]。账号没有设内存上限 [C88]。
@THIRD_PROOF@

没能查到的：系统日志要管理员权限，`dmesg` 和 `journalctl` 都读不了 [C89]，所以没有 08:40:29 那一条的原文；当时的主机内存也没有记录。

占这么多，是因为查因程序每个动作只用一行折线选择，却让整批 128 行都留在内存里。这是从代码看出来的 [C90]；替身上量过，一个动作留下的数从 2,097,152 个减到 16,384 个 [C91]。

**改成 07 跑完再跑 06。** 新的运行脚本只改了排队方式：等 07 五条全过；主机可用内存满 80 GiB 才开始一部分；被终止就停，不再跑 [C92]。判据、清单、装批、查因程序都没有动。发出前本机测试 6 / 6 [C93]，09:54:55 布置到 118 [C94]。PART_00 的结果保留，不重算。

08 的查因程序已改成只留那一行，结果逐动作全等 [C91]；等内存、被终止就停这两条也加上了 [C46]。

## 08 的准备
'''
assert t.count('## 08 的准备\n') == 1
t = t.replace('## 08 的准备\n', new)
a = '|应有却不存在'
row = '|`s07_all_watch_09.txt` [C52]|“更正”一节|\n'
assert t.count(row) == 1
t = t.replace(row, row + '|`supp01_exit137_probe_01.txt`、`supp01_watch_01.txt`、`supp01_mem_02.txt` [C80][C85][C95]|“06 的 PART_01 为什么被终止”一节|\n')
d.write_bytes(t.encode())
p = S / 'report/build_supp01.py'
s = p.read_text(encoding='utf-8')
a = "c_sha('C70', scan)\n"
assert s.count(a) == 1
s = s.replace(a, a + r"""probe, w1, mem = R / 'supp01_exit137_probe_01.txt', R / 'supp01_watch_01.txt', R / 'supp01_mem_02.txt'
c_line('C80', probe, '2026-12-24T08:40:29+08:00 PART_01 exit 137')
c_line('C81', probe, '2026-12-24T09:23:45+08:00 PART_01 exit 137')
c_line('C82', probe, '2026-12-24T09:24:45+08:00 PART_01 try 2')
c_line('C83', probe, 'MemTotal:       131385724 kB')
c_line('C84', probe, 'SwapFree:             64 kB')
c_line('C85', w1, '3264691       51:57 67233088 ')
c_line('C86', probe, 'memory.peak 116528832512')
c_line('C87', probe, 'oom 0 oom_kill 2 oom_group_kill 0')
c_out('C88', probe, r'^  memory\.max max', 3)
c_line('C89', probe, 'dmesg: read kernel buffer failed: Operation not permitted')
c_line('C90', S / 'tools/diag_full_s06.py', 'chosen[t_] = [x[m] for x in sel.layers]')
c_out('C91', K8 / 'records/TEST_MEMORY_FIX.txt', r'^ALL_HOLD 4 of 4', 1)
c_sha('C92', S / 'serial/DIFF_run_r2.txt')
c_out('C93', S / 'serial/TEST_SERIAL.txt', r'^ALL_HOLD 6 of 6', 1)
c_line('C94', R / 'supp01_start_s06_after_07_01.txt', '2026-12-24T09:54:55+08:00 waiting for seed 07')
c_sha('C95', mem)
third = json.loads(Path(sys.argv[7]).read_text(encoding='utf-8'))          # THIRD_ROW, THIRD_END, THIRD_PROOF: written after the attempt has ended
""")
a = "files = [rec, plan, "
assert s.count(a) == 1
s = s.replace(a, "files = [rec, plan, probe, w1, mem, R / 'supp01_start_s06_after_07_01.txt', S / 'serial/run_r2.sh', S / 'serial/after07.sh', S / 'serial/START_S06_AFTER_07.sh', S / 'serial/DIFF_run_r2.txt', S / 'serial/SUMS_BEFORE_START_serial.txt', S / 'serial/TEST_SERIAL.txt', ")
a = "        '@FILES@': "
assert s.count(a) == 1
s = s.replace(a, "        **{'@%s@' % k: v for k, v in third.items()},\n" + a)
s = s.replace('RUNNOTE OUT.md [DRAFT]"""', 'RUNNOTE OUT.md DRAFT THIRD.json"""')
p.write_bytes(s.encode())
