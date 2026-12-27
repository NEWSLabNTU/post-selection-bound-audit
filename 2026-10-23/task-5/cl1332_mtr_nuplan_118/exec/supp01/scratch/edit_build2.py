from pathlib import Path
X = Path(__file__).resolve().parents[2]
p = X / 'supp01/report/build_supp01.py'
s = p.read_text(encoding='utf-8')
for a, b in (("    q['begin'], q['end'] = one(r'^(\\S+) begin %s$' % s, t), one(r'^(\\S+) CAUSE_END', t)\n",
              "    q['begin'], q['end'] = re.findall(r'^(\\S+) begin %s$' % s, t, re.M)[0], one(r'^(\\S+) CAUSE_END %s JUDGE_EXIT 0$' % s, t)          # seed 06 has two run logs\n"),
             ("    q['est'] = sum(int(x) for x in re.findall(r'PART_\\d\\d try 0 listed \\d+ companions \\d+ estimate (\\d+) s', t))\n",
              "    q['est'] = sum({k: int(v) for k, v in re.findall(r'(PART_\\d\\d) try \\d+ listed \\d+ companions \\d+ estimate (\\d+) s', t)}.values())\n    q['killed'] = re.findall(r'^(\\S+) (PART_\\d\\d) exit 137', t, re.M)\n"),
             ("records/TEST_SET_r5.txt', r'", "records/TEST_SET_r5_02.txt', r'"), ("records/TEST_START_S08.txt', r'^ALL_HOLD 18 of 18'", "records/TEST_START_S08_02.txt', r'^ALL_HOLD 19 of 19'"),
             ("records/CHECK_GPU0_JOBS_r2.txt', r'", "records/CHECK_GPU0_JOBS_r3.txt', r'"),
             ("'records/TEST_SET_r5.txt', 'records/TEST_START_S08.txt', 'records/CHECK_GPU0_JOBS_r2.txt'", "'records/TEST_SET_r5_02.txt', 'records/TEST_START_S08_02.txt', 'records/CHECK_GPU0_JOBS_r3.txt', 'test_memory_fix.py', 'records/TEST_MEMORY_FIX.txt'")):
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
p.write_bytes(s.encode())
q = X / 'kit08/STEPS_SEED08_r2.md'
t = q.read_text(encoding='utf-8')
a = '   - 任何一步不过就停在那一步，'
assert t.count(a) == 1
t = t.replace(a, '   - 查因每一部分开始前，主机可用内存不到 80 GiB 就等；被终止（退出码 137）就停，不自动重跑。程序每个动作只留自己那一行折线选择，不再留整批。\n' + a)
q.write_bytes(t.encode())
d = X / 'supp01/report/DRAFT_r1.md'
t = d.read_text(encoding='utf-8')
a = '|两份启动脚本从头到尾预演 [C46]|18 / 18|'
assert t.count(a) == 1
d.write_bytes(t.replace(a, '|两份启动脚本从头到尾预演 [C46]|19 / 19|').encode())
