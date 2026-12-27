"""Fills DRAFT_r1.md from saved records and writes the claims block; refuses if a criterion, a count or the margin rule does not hold.
usage: python -B build_supp01.py FINAL_RECORD SCAN_OUT SCAN_TEXT RUNNOTE OUT.md DRAFT THIRD.json"""
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

T5 = Path('D:/Codex/2026-10-23/task-5')
D = T5 / 'cl1332_mtr_nuplan_118'
X, E = D / 'exec', T5 / 'cl829_mtr_formal_training_entry/exec'
S, K8 = X / 'supp01', X / 'kit08'
R, P = E / 'eval_4090_118_20261212/records', E / 'eval_4090_production_20261212'
lines = lambda p: Path(p).read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n').lstrip('\ufeff').split('\n')
text = lambda p: '\n'.join(lines(p))
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
win = lambda p: 'T5\\' + str(Path(p).resolve().relative_to(T5.resolve())).replace('/', '\\')
esc = lambda s: s.replace('|', '\\|')
claims, used = [], set()


def put(cid, *f):
    if cid in used:
        raise SystemExit('id twice ' + cid)
    used.add(cid)
    claims.append(' | '.join((cid,) + f))


def c_sha(cid, p, kind='sha'):
    put(cid, kind, win(p), sha(p))


def c_line(cid, p, want, nth=0, count=1, kind='line'):
    hit = [i for i, x in enumerate(lines(p), 1) if want in x]
    if len(hit) != count:
        raise SystemExit('%s: %d lines hold %r in %s' % (cid, len(hit), want, p))
    put(cid, kind, win(p), str(hit[nth]), 'contains "%s"' % esc(want))


def c_seed(cid, seed, want):
    """A line of the final record inside the part of one seed."""
    x = lines(rec)
    i = x.index('== ' + seed)
    j = min([k for k in range(i + 1, len(x)) if x[k].startswith('== s0')] or [len(x)])
    hit = [k + 1 for k in range(i, j) if want in x[k]]
    if len(hit) != 1:
        raise SystemExit('%s: %d lines of %s hold %r' % (cid, len(hit), seed, want))
    put(cid, 'line', win(rec), str(hit[0]), 'contains "%s"' % esc(want))


def c_out(cid, p, regex, n):
    got = sum(1 for x in lines(p) if re.search(regex, x))
    if got != n or '|' in regex:
        raise SystemExit('%s: regex %r hits %d, wanted %d' % (cid, regex, got, n))
    put(cid, 'output', win(p), 'regex ' + regex, 'exactly %d' % n)


def one(regex, s):
    m = re.findall(regex, s, re.M)
    if len(m) != 1:
        raise SystemExit('%d hits of %r' % (len(m), regex))
    return m[0]


rec, scan, scan_text, note, out = map(Path, sys.argv[1:6])
draft = Path(sys.argv[6]) if len(sys.argv) > 6 else Path(__file__).resolve().parent / 'DRAFT_r1.md'
plan = R / 'supp01_wait_plan_01.txt'
cut = lambda p: {a: b for a, b in zip(*[iter(re.split(r'(?m)^== (s0[67])$', text(p))[1:])] * 2)}
run, pl = cut(rec), cut(plan)
z = {}
for s, listed, near, parts in (('s07', 2475, 4954, 11), ('s06', 2127, 4263, 10)):
    t, q = run[s], {}
    if len(re.findall(r'^PASS F[1-5] ', t, re.M)) != 5 or re.search(r'^FAIL', t, re.M) or one(r'^SELFTEST (\d)/5$', t) != '5' or not re.search(r'CAUSE_END %s JUDGE_EXIT 0$' % s, t, re.M):
        raise SystemExit('REFUSED: criteria of ' + s)
    if one(r'^VERDICT (.*)$', t) != 'cause established: single-precision rounding, amplified by map selection':
        raise SystemExit('REFUSED: verdict of ' + s)
    q['n'], q['l'] = map(int, one(r'^FACT tested (\d+) listed (\d+)$', t))
    m = one(r'^MERGED (\d+) actions of (\d+) parts, listed (\d+), companions (\d+)', t)
    if (q['n'], q['l']) != (listed + near, listed) or tuple(map(int, m)) != (listed + near, parts, listed, near):
        raise SystemExit('REFUSED: counts of ' + s)
    q['s'], q['d'] = one(r'^FACT largest gap between the packings, mm: single (\S+) double (\S+)$', t)
    q['c'], c64 = map(int, one(r'^FACT changed selections: single (\d+) actions, double (\d+) actions$', t))
    q['a'], q['ac'] = map(int, one(r'^FACT above 1 mm in single: (\d+), of these with a changed selection (\d+)$', t))
    q['u'], q['um'] = one(r'^FACT above 0.1 mm in single without changed selection: (\d+), largest (\S+) mm$', t)
    q['m'] = one(r'^FACT distance of single from double, mm, median: (\S+) (\S+)$', t)
    q['p'], q['same'] = one(r'^FACT double: largest probability gap (\S+), Top-1 equal (\S+)$', t)
    q['comp'] = one(r'^FACT companions: (\d+) above 0.1 mm, largest (\S+) mm, with a changed selection (\d+)$', t)
    q['moved'] = [json.loads(x) for x in re.findall(r'^CHANGED_TOP1 (\{.*\})$', t, re.M)]
    q['margin'] = {(d['window'], d['row']): d for d in (json.loads(x) for x in re.findall(r'^MARGIN HOLDS (\{.*\})$', pl[s], re.M))}
    if c64 or len(q['moved']) != 3 or len(q['margin']) != 3 or 'MARGIN_RULE 3 of 3 changed actions hold' not in pl[s] or not re.search(r'^COUNT EQUAL ', pl[s], re.M):
        raise SystemExit('REFUSED: Top-1 changes of ' + s)
    q['parts'] = re.findall(r'^(\S+) (PART_\d\d) exit 0 waits (\d+) failures (\d+)$', t, re.M)
    q['begin'], q['end'] = re.findall(r'^(\S+) begin %s$' % s, t, re.M)[0], one(r'^(\S+) CAUSE_END %s JUDGE_EXIT 0$' % s, t)          # seed 06 has two run logs
    q['t0'] = one(r'^(\S+) plan exit 0$', t)
    q['est'] = sum({k: int(v) for k, v in re.findall(r'(PART_\d\d) try \d+ listed \d+ companions \d+ estimate (\d+) s', t)}.values())
    q['killed'] = re.findall(r'^(\S+) (PART_\d\d) exit 137', t, re.M)
    q['last'] = {k: v for v, k in re.findall(r'^(\S+) (PART_\d\d) try ', t, re.M)}
    if len(q['parts']) != parts:
        raise SystemExit('REFUSED: parts of ' + s)
    z[s] = q
a, b = z['s07'], z['s06']
ts = lambda x: datetime.fromisoformat(x)
hm = lambda sec: '%d 小时 %02d 分' % (sec // 3600, sec % 3600 // 60)
n = lambda v: '{:,}'.format(int(v))
g = lambda v: '%.3f' % v if v >= 1e-3 else '%.2g' % v
span = lambda q: '%s → %s' % (q['begin'][5:19].replace('T', ' '), q['end'][11:19] if q['end'][:10] == q['begin'][:10] else q['end'][5:19].replace('T', ' '))
took = lambda q: '%s / %s' % (hm(q['est']), hm(int(sum((ts(x[0]) - ts(q['last'][x[1]])).total_seconds() for x in q['parts']))))          # the attempts that ended well
again = lambda q: '%d 次 / %d 次' % (sum(int(x[3]) for x in q['parts']), sum(int(x[2]) for x in q['parts']))
rows = ['|种子|窗号前 8 位 / 动作行号|被查还是陪测|前两名概率差|最大概率变化|64 条最大差（mm）：单精度 → 双精度|双精度下两种装批首选|', '|---|---|---|---:|---:|---|---|']
odd = None
for s, q in (('07', a), ('06', b)):
    for r in q['moved']:
        d = q['margin'][r['window'], r['row']]
        rows.append('|%s|`%s` / %d|%s|%s|%s|%.4g → %.2g|%s|' % (s, r['window'][:8], r['row'], '被查' if r['listed_over'] else '陪测', g(d['margin']), g(d['largest_p_change']), r['gap32_mm'], r['gap64_mm'], '相同' if r['same_top1_64'] else '不同'))
        if r['listed_over']:
            odd = (s, r, d) if odd is None else sys.exit('two listed changes')
if odd[0] != '07' or not odd[1]['same_top1_64']:
    raise SystemExit('REFUSED: the text on the changed action does not fit')
r, d = odd[1:]
odd_text = ('07 那个真的换了首选的动作（窗 `%s`）也查明了：单精度下两种装批差 %.1f mm，双精度下差 %.2g mm，首选相同 [C18]。它的折线选择在单精度下%s，在双精度下没变 [C18]。'
            % (r['window'][:8], r['gap32_mm'], r['gap64_mm'], '变了' if r['changed32'] else '没有变'))
facts = '\n'.join(['- 单精度下超过 1 mm 的动作里，折线选择变了的：07 有 %s / %s 个，06 有 %s / %s 个 [C19][C28]。' % (n(a['ac']), n(a['a']), n(b['ac']), n(b['a'])),
                   '- 折线选择没变、但差超过 0.1 mm 的：07 有 %s 个，最大 %s mm；06 有 %s 个，最大 %s mm [C29][C35]。' % (n(a['u']), a['um'], n(b['u']), b['um']),
                   '- 陪测动作里超过 0.1 mm 的：07 有 %s 个，最大 %s mm；06 有 %s 个，最大 %s mm [C36][C37]。陪测同样五条全过。' % (n(a['comp'][0]), a['comp'][1], n(b['comp'][0]), b['comp'][1])])
c_sha('C01', E / 'eval_4090_118_20261212/tools/run118.py', 'exec')
supp = D / 'SUPP01_MTR_NUPLAN_118_FULL_COMPARE_CAUSE_20261224.md'
c_sha('C02', supp)
c_line('C03', X / 'OWNER_MT118_01.txt', '不读标签，不评分', kind='ruling')
c_out('C04', D / 'CLAIMS_SUPP01_MTR_NUPLAN_118_FULL_COMPARE_CAUSE_20261224.txt', r'^RESULT: PASS$', 1)
c_line('C05', supp, '06 当时用两张卡跑，两卡对照逐位相同')
k4 = P / 'REPORT_CL1017_27_K4_CERT_ZERO_GATES_S06_20261213.md'
c_line('C06', k4, '一颗种子、2,915 个窗口、一张 4090')
c_line('C07', k4, '所以噪声按放行件用两张卡跑')
c_out('C10', rec, r'^PASS F[1-5] ', 10)
c_out('C11', rec, r'^VERDICT cause established: single-precision rounding, amplified by map selection$', 2)
c_out('C12', rec, r'^SELFTEST 5/5$', 2)
for cid, w in (('C13', 's07'), ('C14', 's06')):
    q = z[w]
    c_seed(cid, w, 'FACT largest gap between the packings, mm: single %s double %s' % (q['s'], q['d']))
for cid, w in (('C15', 's07'), ('C16', 's06')):
    q = z[w]
    c_seed(cid, w, 'FACT changed selections: single %d actions, double 0 actions' % q['c'])
for cid, w in (('C17', 's07'), ('C78', 's06')):
    c_line(cid, S / ('tools/diag_full_%s.py' % w), "E.load_input(Path(job['inputs_root']) / r['window_id'] / 'INPUT.json', r['input_sha256'])")
c_out('C18', rec, r'^CHANGED_TOP1 .*"window": "%s"' % r['window'], 1)
for cid, w in (('C19', 's07'), ('C28', 's06')):
    q = z[w]
    c_seed(cid, w, 'FACT above 1 mm in single: %d, of these with a changed selection %d' % (q['a'], q['ac']))
for cid, w in (('C29', 's07'), ('C35', 's06')):
    q = z[w]
    c_seed(cid, w, 'FACT above 0.1 mm in single without changed selection: %s, largest %s mm' % (q['u'], q['um']))
for cid, w in (('C36', 's07'), ('C37', 's06')):
    q = z[w]
    c_seed(cid, w, 'FACT companions: %s above 0.1 mm, largest %s mm' % q['comp'][:2])
c_sha('C20', S / 'ACCEPTANCE_PLAN_SUPP01.md')
c_sha('C21', S / 'tools/plan_cause.py', 'exec')
c_out('C22', plan, r'^COUNT EQUAL ', 2)
c_line('C23', plan, 'PLAN {"batches_of_the_formal_ledger": 2052, "companions": 4954')
c_line('C24', plan, 'PLAN {"batches_of_the_formal_ledger": 1926, "companions": 4263')
c_sha('C25', S / 'tools/DIFF_diag_full_s07.txt')
c_sha('C26', P / 'tools/judge_float64_r2.py', 'exec')
c_line('C30', plan, 'MARGIN_RULE 3 of 3 changed actions hold', 0, 2)
c_line('C31', plan, 'MARGIN_RULE 3 of 3 changed actions hold', 1, 2)
c_line('C32', rec, 'CAUSE_END s07 JUDGE_EXIT 0')
c_line('C33', rec, 'CAUSE_END s06 JUDGE_EXIT 0')
c_out('C34', plan, r'^2026-12-24T07:59:3[59]\+08:00 plan exit 0$', 2)
c_sha('C40', K8 / 'STEPS_SEED08_r2.md')
c_sha('C41', K8 / 'judge_k4.py')
c_sha('C42', K8 / 'two_card_ledger.py')
c_sha('C43', K8 / 'make_set_r3.py')
c_out('C44', K8 / 'records/TEST_TWO_CARDS.txt', r'^ALL_HOLD 18 of 18', 1)
c_out('C45', K8 / 'records/TEST_SET_r5_02.txt', r'^SUMMARY 37/37', 1)
c_out('C46', K8 / 'records/TEST_START_S08_02.txt', r'^ALL_HOLD 19 of 19', 1)
c_out('C47', K8 / 'records/CHECK_GPU0_JOBS_r3.txt', r'^ALL_HOLD 11 of 11', 1)
c_out('C48', K8 / 'records/CHECK_GPU0_JOBS_first_reference_wrong.txt', r'^NOT_ALL 8 of 9', 1)
c_sha('C50', X / 'REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md')
c_line('C51', X / 'compare_s07/START_FULL_COMPARE_S07_r2.sh', 'echo "$(date -Is) FULL_EXIT $?"')
w9 = R / 's07_all_watch_09.txt'
c_line('C52', w9, 'NAMED_VALUES 3 of 3 hold')
c_line('C53', w9, 'NAMED_VALUES 4 of 4 hold')
c_out('C54', w9, r'^READBACK PASS .*"n_problems": 0', 2)
c_sha('C60', R / 'supp01_start_cause_full_01.txt')
c_line('C61', R / 'supp01_start_cause_full_03.txt', 'START_DONE')
c_out('C62', S / 'TEST_START.txt', r'^ALL_HOLD 6 of 6', 1)
tests = S / 'TEST_CAUSE_t6.txt'
c_out('C63', tests, r'^ALL_HOLD 14 of 14', 1)
c_sha('C64', S / 'SUMS_BEFORE_START_r3.txt')
c_sha('C70', scan)
probe, w1, mem = R / 'supp01_exit137_probe_01.txt', R / 'supp01_watch_01.txt', R / 'supp01_mem_02.txt'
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
o2, st2 = X / 'OWNER_MT118_02.txt', R / 'supp01_state_02.txt'
c_line('C71', o2, '重跑如果再被终止，不要第三次照原样跑', kind='ruling')
c_line('C72', o2, '07 跑完再接 06，以及 80 GiB 内存线、被终止就停，都批准', kind='ruling')
c_line('C73', o2, '06 PART_01 第三次的结果保留，照原判据核对，偏离写进报告', kind='ruling')
c_line('C74', st2, '2026-12-24T10:37:12+08:00 PART_04 exit 0 waits 0 failures 0')
c_line('C75', probe, '2026-12-24T08:54:30+08:00 PART_01 exit 0 waits 0 failures 0')
c_line('C76', o2, '08 的检查点一到，08 优先', kind='ruling')
c_out('C77', S / 'serial/TEST_PAUSE.txt', r'^ALL_HOLD 8 of 8', 1)
c_line('C96', mem, '2026-12-24T10:12:57+08:00 PART_01 exit 0 waits 0 failures 2')
c_line('C97', mem, 'CAUSE_END s06 PAUSED before PART_02')
c_line('C98', mem, '10:10:48 s07_GiB 39.3 s06_GiB 62.8 ')
c_line('C99', mem, '10:12:19 s07_GiB 39.2 s06_GiB 62.7 MemFree: 0.8 MemAvailable: 7.5 ')
third = json.loads(Path(sys.argv[7]).read_text(encoding='utf-8'))          # THIRD_ROW, THIRD_END, THIRD_PROOF: written after the attempt has ended
for cid, s in (('N01', '分级说明'), ('N02', '本次没有做的事，由我逐条核过派发后写下'), ('N03', '占位输入和替身的性质，由我说明'), ('N04', '底单各行的分类由我判断'), ('N05', '对扫描输出的归类说明'), ('N06', '由第三次的内存记录和 07 各部分的起止时间推出，不是当时的读数'), ('N07', '本会话里发生的先后次序，由我说明')):
    put(cid, 'nocode', s)
files = [rec, S / 'remote_r2/wait_final.sh', plan, probe, w1, mem, R / 'supp01_start_s06_after_07_01.txt', S / 'serial/run_r2.sh', S / 'serial/after07.sh', S / 'serial/START_S06_AFTER_07.sh', S / 'serial/DIFF_run_r2.txt', S / 'serial/SUMS_BEFORE_START_serial.txt', S / 'serial/TEST_SERIAL.txt', S / 'serial/PAUSE_S06_FOR_08.sh', S / 'serial/RESUME_S06_AFTER_08.sh', S / 'serial/DIFF_run_r3.txt', S / 'serial/TEST_PAUSE.txt', X / 'OWNER_MT118_02.txt', R / 'supp01_start_cause_full_01.txt', R / 'supp01_start_cause_full_03.txt', S / 'ACCEPTANCE_PLAN_SUPP01.md', S / 'SUMS_BEFORE_START.txt', S / 'SUMS_BEFORE_START_r3.txt', S / 'start_r3/START_CAUSE_FULL_r3.sh'] + \
        [S / 'tools' / f for f in ('plan_cause.py', 'diag_full_s07.py', 'diag_full_s06.py', 'DIFF_diag_full_s07.txt', 'DIFF_diag_full_s06.txt', 'merge_cause.py')] + [tests, S / 'TEST_START.txt'] + \
        [K8 / f for f in ('STEPS_SEED08_r2.md', 'two_card_ledger.py', 'judge_k4.py', 'make_seed_r4.py', 'make_set_r3.py', 'DIFF_make_seed_r4.py.txt', 'DIFF_make_set_r3.py.txt', 'check_gpu0_jobs.py', 'test_two_cards.py', 'test_set_r5.py', 'test_start_s08.py',
                          'records/TEST_TWO_CARDS.txt', 'records/TEST_SET_r5_02.txt', 'records/TEST_START_S08_02.txt', 'records/CHECK_GPU0_JOBS_r3.txt', 'test_memory_fix.py', 'records/TEST_MEMORY_FIX.txt')] + [scan]
fill = {'@S7@': a['s'], '@S6@': b['s'], '@D7@': a['d'], '@D6@': b['d'], '@CH7@': n(a['c']), '@CH6@': n(b['c']), '@ODD@': odd_text, '@N7@': n(a['n']), '@N6@': n(b['n']), '@M7@': '%s 和 %s' % a['m'], '@M6@': '%s 和 %s' % b['m'], '@FACTS@': facts,
        '@TOP1_TABLE@': '\n'.join(rows), '@T7@': span(a), '@T6@': span(b), '@E7@': took(a), '@E6@': took(b), '@R7@': again(a), '@R6@': again(b),
        '@CERT_GUESS@': '07 的证书账一张共用卡跑了 23 小时多 [C05]。08 用两张卡，按进程数加倍粗算，约减一半；没有实测 [N03]。', '@RUNNOTE@': text(note).strip(), '@REC@': rec.name, '@SCAN@': scan.name, '@SCAN_TEXT@': text(scan_text).strip(),
        **{'@%s@' % k: v for k, v in third.items()},
        '@FILES@': '\n'.join('%s  %s' % (win(p), sha(p)) for p in files), '@CLAIMS@': '\n'.join(claims)}
s = text(draft)
for k, v in fill.items():
    if k not in s:
        raise SystemExit('placeholder missing ' + k)
    s = s.replace(k, v)
if re.search(r'@[A-Z0-9_]+@', s):
    raise SystemExit('left: %s' % re.findall(r'@[A-Z0-9_]+@', s))
tags = set(re.findall(r'\[([CN]\d+)\]', s.split('```claims')[0]))
print('claims without a tag:', sorted(used - tags), '| tags without a claim:', sorted(tags - used))
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('OUT', out, sha(out))
