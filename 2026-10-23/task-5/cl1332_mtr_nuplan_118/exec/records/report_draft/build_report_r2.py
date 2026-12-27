"""r2 of build_report.py: adds the Top-1 detail record.  Fill REPORT_DRAFT_r4.md from saved records and write the claims block.
usage: python -B build_report.py FINAL_RECORD M3_OUT M4_OUT SCAN_OUT SCAN_TEXT_FILE CONCLUSION_FILE OUT.md
Every number of the full table is read from the FULL lines; every line number is searched, never typed; every digest is computed here."""
import hashlib
import json
import re
import sys
from pathlib import Path

T5 = Path('D:/Codex/2026-10-23/task-5')
X = T5 / 'cl1332_mtr_nuplan_118/exec'
E = T5 / 'cl829_mtr_formal_training_entry/exec'
R = E / 'eval_4090_118_20261212/records'
P = E / 'eval_4090_production_20261212'
K = E / 'k7_s07_cause_release_20261222/records/draft4'
text = lambda p: Path(p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n').lstrip('\ufeff')
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
win = lambda p: 'T5\\' + str(Path(p).resolve().relative_to(T5.resolve())).replace('/', '\\')
esc = lambda s: s.replace('|', '\\|')
claims, used_ids = [], set()


def put(cid, *f):
    if cid in used_ids:
        raise SystemExit('id twice ' + cid)
    used_ids.add(cid)
    claims.append(' | '.join((cid,) + f))


def c_sha(cid, p, kind='sha'):
    put(cid, kind, win(p), sha(p))


def c_line(cid, p, want, nth=0, count=None, kind='line'):
    raw = Path(p).read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n').split('\n')
    hit = [i for i, x in enumerate(raw, 1) if want in x]
    if not hit or (count is None and len(hit) != 1) or (count is not None and len(hit) != count):
        raise SystemExit('%s: %d lines hold %r in %s' % (cid, len(hit), want, p))
    put(cid, kind, win(p), str(hit[nth]), 'contains "%s"' % esc(want))


def c_out(cid, p, regex, n):
    raw = Path(p).read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n').split('\n')
    got = sum(1 for x in raw if re.search(regex, x))
    if got != n or '|' in regex:
        raise SystemExit('%s: regex %r hits %d, wanted %d' % (cid, regex, got, n))
    put(cid, 'output', win(p), 'regex ' + regex, 'exactly %d' % n)


rec, m3, m4, scan, scan_text, concl, out = map(Path, sys.argv[1:8])
draft = X / 'records/report_draft/REPORT_DRAFT_r4.md'
t = text(rec)
res = {d['job']: d for d in (json.loads(x) if x.endswith('}') else {'job': re.search(r'"job": "([^"]+)"', x).group(1), 'actions': int(re.search(r'"actions": (\d+)', x).group(1)),
       'seconds': float(re.search(r'"seconds": ([\d.]+)', x).group(1)), 'windows': int(re.search(r'"windows": (\d+)', x).group(1)), 'missing': int(re.search(r'"missing": (\d+)', x).group(1))}
       for x in re.findall(r'(?m)^RESULT (.+)$', t))}
F, C = res['prod_formal_s07'], res['prod_certificate_s07']
for d in (F, C):
    if (d['windows'], d['actions'], d['missing']) != (2915, 2563170, 0):
        raise SystemExit('ledger not complete')
full = {d['name'][-3:]: d for d in (json.loads(x) for x in re.findall(r'(?m)^FULL (\{.+\})$', t))}
a, b = full['s07'], full['s06']
for d in (a, b):
    if (d['windows'], d['actions'], d['labels_read']) != (2915, 2563170, False):
        raise SystemExit('comparison not complete')
n = lambda v: '{:,}'.format(v)
mm = lambda v: '无' if v is None else ('%.3f' % v if v >= 0.001 else '%.2e' % v)
p2 = lambda v: '%.2g' % v if v >= 1e-3 else '%.1e' % v
rows = [('首选换了的动作', 'top1_changes', n), ('　换了的动作里，正式账前两名概率差最大', 'top1_change_largest_margin', p2), ('首选差超过 0.1 mm 的动作', 'top1_above_0.1mm', n), ('首选差超过 1 mm 的动作', 'top1_above_1mm', n), ('首选最大差（mm）', 'top1_max_mm', mm),
        ('　其中首选没换的：超过 0.1 mm', 'top1_same_number_above_0.1mm', n), ('　其中首选没换的：超过 1 mm', 'top1_same_number_above_1mm', n), ('　其中首选没换的：最大差（mm）', 'top1_same_number_max_mm', mm),
        ('保留六条的名单变了的动作', 'kept_set_changes', n), ('保留六条差超过 0.1 mm 的动作', 'kept_above_0.1mm', n), ('保留六条差超过 1 mm 的动作', 'kept_above_1mm', n), ('保留六条最大差（mm）', 'kept_max_mm', mm),
        ('全部 64 条差超过 0.1 mm 的动作', 'all64_above_0.1mm', n), ('全部 64 条差超过 1 mm 的动作', 'all64_above_1mm', n), ('全部 64 条最大差（mm）', 'all64_max_mm', mm), ('任一条轨迹的概率最大差', 'probs_max_abs', p2)]
table = ['|正式账对证书账，各 2,563,170 个动作|07 [C80]|06 [C81]|', '|---|---:|---:|'] + ['|%s|%s|%s|' % (name, f(a[k]), f(b[k])) for name, k, f in rows]
chain = re.findall(r'(?m)^(\S+) end prod_certificate_s07 rc (\d+)$', t)
if len(chain) != 1:
    raise SystemExit('chain end of the certificate')
end = re.match(r'\d{4}-(\d\d-\d\d)T(\d\d:\d\d:\d\d)', chain[0][0])
end = end.group(1) + ' ' + end.group(2)
w4 = re.findall(r'(?m)^(ALL_HOLD|NOT_ALL) (\d+) of (\d+)', text(m4))
if len(w4) != 1 or w4[0][0] != 'ALL_HOLD' or not re.search(r'(?m)^ALL_HOLD 2 of 2', text(m3)):
    raise SystemExit('M3 or M4 does not hold')

det = R / 's07_s06_detail_top1_01.txt'
part = re.split(r'(?m)^== seed (0[67])$', text(det))
acts = {part[i]: [json.loads(x) for x in re.findall(r'(?m)^ACTION (\{.+\})$', part[i + 1])] for i in (1, 3)}
moved = [('07', z) for z in acts['07'] if z['changed']] + [('06', z) for z in acts['06'] if z['changed']]
if len(moved) != a['top1_changes'] + b['top1_changes'] or abs(max(z['margin'][0] for s, z in moved if s == '07') - a['top1_change_largest_margin']) > 1e-12 \
        or max(z['gap_mm'] for s, z in moved if s == '07') != a['top1_max_mm'] or max(z['gap_mm'] for s, z in moved if s == '06') != b['top1_max_mm']:
    raise SystemExit('detail and full comparison differ')
odd = [z for s, z in moved if z['margin'][0] > 1e-4]
if len(odd) != 1 or odd[0] is not acts['07'][0]:
    raise SystemExit('the text speaks of one changed action of seed 07 without a tie')
o = odd[0]
own = lambda z: max(z['first_number_moved_mm'], z['second_number_moved_mm'])
ctab = ['|种子|窗号前 8 位 / 动作行号|前两名概率差（正式账）|首选差（mm）|这两条候选自己动了（mm，取大）|', '|---|---|---:|---:|---:|'] + [
    '|%s [%s]|`%s` / %d|%s|%.1f|%s|' % (s, 'C84' if z is o else 'C83' if s == '07' else 'C85', z['window'][:8], z['action'], p2(z['margin'][0]), z['gap_mm'], '%.1f' % own(z) if own(z) >= 1 else '%.4f' % own(z)) for s, z in moved]

J = X / 'records/JUDGE07_s07_wait_02.txt'
k7, wait = R / 'k7cause07_wait_r3_01.txt', R / 's07_checks_wait_02.txt'
prof, t7, t6, st = R / 's07_profiles_read_03.txt', R / 's07_full_compare_start_01.txt', R / 's06_full_compare_start_01.txt', R / 's07_prod_start_01.txt'
D = T5 / 'cl1332_mtr_nuplan_118'
c_sha('C01', E / 'eval_4090_118_20261212/tools/run118.py', 'exec')
c_sha('C02', D / 'DISPATCH_MTR_NUPLAN_118_20261222.md')
c_line('C03', X / 'OWNER_MT118_01.txt', '不读标签，不评分', kind='ruling')
c_out('C04', D / 'CLAIMS_DISPATCH_MTR_NUPLAN_118_20261222.txt', r'^RESULT: PASS$', 1)
c_out('C10', k7, r'^PASS F[1-5]$', 5)
c_line('C11', k7, 'VERDICT cause established: single-precision rounding, amplified by map selection')
c_line('C12', k7, 'FACT windows tested 71, listed 11')
c_line('C13', k7, 'FACT control: 8 of 11 listed windows above 0.1 mm again, 0 other windows above 0.1 mm, map selection changed by the functions alone in 4 windows')
c_line('C14', k7, 'CONTROL implementation not ruled out, a reading also expected when only the rounding differs')
c_line('C15', k7, 'FACT single precision: 1 windows above 1 mm, 1 of them with a changed map selection')
c_line('C16', k7, 'FACT single precision: 10 windows above 0.1 mm without a changed map selection, largest 0.1952 mm')
c_sha('C17', K / 'launch_k7cause07_r3.sh')
c_sha('C18', K / 'run_cause07.py')
c_out('C20', wait, r'^PASS F[1-5] ', 15)
c_out('C21', wait, r'^\S+ end gpu1_.*_s07 rc 0$', 3)
c_out('C22', J, r'^PASS K[18] ', 2)
c_out('C23', J, r'^FAIL K[567] .*within 1 mm$', 3)
for cid, k, tail in (('C24', 'K6b', 'top1 0 keptset 0 >0.1mm 1020 >1mm 21'), ('C25', 'K5', 'top1 0 keptset 0 >0.1mm 1 >1mm 1'), ('C26', 'K6a', 'top1 0 keptset 0 >0.1mm 47 >1mm 16')):
    c_line(cid, J, tail)
for cid, s in (('C27', 'single 23.2701 double 2.46e-10'), ('C28', 'single 4.2405 double 1.11e-10'), ('C29', 'single 12.3162 double 1.74e-10')):
    c_line(cid, wait, 'FACT largest gap between the packings, mm: ' + s)
for cid, s in (('C73', '97 actions, double 0 actions'), ('C74', '1 actions, double 0 actions'), ('C75', '43 actions, double 0 actions')):
    c_line(cid, wait, 'FACT changed selections: single ' + s)
for cid, s in (('C76', '21, of these with a changed selection 21'), ('C77', '1, of these with a changed selection 1'), ('C78', '16, of these with a changed selection 16')):
    c_line(cid, wait, 'FACT above 1 mm in single: ' + s)
c_out('C30', P / 'records/judge_checks_final_01.txt', r'^PAIR K6b .*>0\.1mm 43 >1mm 22$', 1)
c_line('C31', prof, '"kept_above": 2, "kept_max_mm": 0.25939996874667565')
c_line('C32', prof, '"kept_above": 1, "kept_max_mm": 1.1818793173358957')
c_line('C33', prof, '"kept_above": 2, "kept_max_mm": 0.2954088216463421')
c_sha('C34', E / 'cl1330_nuplan_pc_20261222/s07/prod_r1/tools/judge07.py')
for base, p in ((('C35', 'C37', 'C38'), t7), (('C36', 'C68', 'C69'), t6)):
    for cid, k in zip(base, ('K6b', 'K5', 'K6a')):
        c_line(cid, p, '"labels_read": false, "name": "%s"' % k)
c_line('C39', P / 'REPORT_CL1017_21_PACKING_CAUSE_20261212.md', '全量的差异要等两份账本出来再数')
c_line('C40', rec, '"job": "prod_formal_s07"')
c_line('C41', rec, '"job": "prod_certificate_s07"')
c_out('C42', rec, r'^READBACK PASS .*"n_problems": 0.*"packing": "formal".*"windows": 2915', 1)
c_out('C43', rec, r'^READBACK PASS .*"n_problems": 0.*"packing": "certificate".*"windows": 2915', 1)
c_line('C44', rec, 'end prod_formal_s07 rc 0')
c_line('C45', rec, 'end prod_certificate_s07 rc 0')
c_line('C46', st, 'CHAIN_PID 245677')
c_line('C79', st, 'READBACK_PID 245678')
c_sha('C47', X / 's07_r1/start/START_PROD_S07.sh')
c_line('C48', R / 's07_prod_watch_06.txt', 'PC_END 2026-12-23T13:46')
c_out('C50', X / 'records/CHECK_M1_s07.txt', r'^ALL_HOLD 13 of 13', 1)
c_out('C51', X / 'records/CHECK_M2_s07.txt', r'^ALL_HOLD 6 of 6', 1)
c_out('C52', m3, r'^ALL_HOLD 2 of 2', 1)
c_out('C53', m4, r'^ALL_HOLD %s of %s' % w4[0][1:], 1)
c_out('C54', rec, r'"labels_read": true', 0)
c_sha('C55', X / 'records/PRE_RUN_SHA_s07.txt')
for cid, f in (('C56', 'chain_checks_s07.sh'), ('C57', 'chain_prod_s07.sh'), ('C58', 'diag_float64_s07.py'), ('C59', 'diag_map_selection_s07.py')):
    c_sha(cid, X / ('s07_r1/DIFF_%s.txt' % f))
c_sha('C60', X / 'kit/STEPS_SEED08.md')
c_sha('C61', X / 'records/TEST_SET_s08_placeholder_01.txt')
c_sha('C62', X / 'records/TEST_SET_s07_r1_03_with_r4.txt')
c_sha('C64', X / 'compare_s07/compare_ledgers.py')
c_sha('C65', X / 'compare_s07/top1_gap.py')
c_sha('C66', X / 'compare_s07/full_compare_r2.py')
c_out('C67', t7, r'^NAMED_VALUES 7 of 7 hold', 3)
c_out('C70', t6, r'^NAMED_VALUES 7 of 7 hold', 3)
c_sha('C71', X / 'compare_s06/START_FULL_COMPARE_S06.sh')
c_sha('C72', scan)
c_line('C80', rec, '"labels_read": false, "name": "formal_vs_certificate_s07"')
c_line('C81', rec, '"labels_read": false, "name": "formal_vs_certificate_s06"')
c_out('C82', rec, r' FULL_EXIT 0$', 2)
c_line('C83', det, 'DETAIL formal_vs_certificate_s07 AGREES_WITH_FULL')
c_line('C84', det, '"window": "%s"' % o['window'], count=2)
c_line('C85', det, 'DETAIL formal_vs_certificate_s06 AGREES_WITH_FULL')
c_sha('C86', X / 'detail_top1/detail_top1.py')
c_sha('C87', X / 'detail_top1/START_DETAIL_TOP1.sh')
for cid, s in (('N01', '分级说明和共用卡状况的转述'), ('N02', '本次没有做的事和第 0 步的结果，由我逐条核过派发后写下'), ('N03', '负责人给定的措辞，来源是本会话 12-22 的消息，存在 NOTES_REPORT_K7_WORDING.md'),
               ('N04', '派发规定的沿用范围'), ('N05', '作废的范围、原因和 M4 查验范围的说明'), ('N06', '说明哪些动作没有查过原因；推断和已证实分开写'), ('N07', '执行过程的记述'), ('N08', '底单各行的分类由我判断'), ('N09', '对扫描输出的归类说明'), ('N10', '量的定义和报告之间的关系')):
    put(cid, 'nocode', s)

files = [X / 's07_r1/SUMS.txt', X / 's07_r1/start/START_CHECKS_S07.sh', X / 's07_r1/start/START_PROD_S07.sh', X / 'compare_s07/START_FULL_COMPARE_S07_r2.sh', X / 'compare_s06/START_FULL_COMPARE_S06.sh',
         X / 'compare_s07/full_compare_r2.py', X / 'kit/check_m.py', X / 'kit/STEPS_SEED08.md', X / 'ACCEPTANCE_PLAN_S07.md', X / 'records/PRE_RUN_SHA_s07.txt', X / 'records/CHECK_M1_s07.txt', X / 'records/CHECK_M2_s07.txt', m3, m4, J,
         X / 's07_r1/DIFF_chain_checks_s07.sh.txt', X / 's07_r1/DIFF_chain_prod_s07.sh.txt', X / 's07_r1/DIFF_diag_float64_s07.py.txt', X / 's07_r1/DIFF_diag_map_selection_s07.py.txt', k7, wait, prof, st, t7, t6, rec, X / 'detail_top1/detail_top1.py', X / 'detail_top1/START_DETAIL_TOP1.sh', det, scan]
fill = {'@CHANGED_TABLE@': '\n'.join(ctab), '@ODD_MOVE@': '%.1f' % o['first_number_moved_mm'], '@ODD_P@': '%.3f 变成 %.3f' % (o['p_formal'][0], o['p_certificate'][0]), '@ODD_WIN@': '`%s`' % o['window'][:8],
        '@FULL_TABLE@': '\n'.join(table), '@FULL_CONCLUSION@': text(concl).strip(), '@CERT_END@': end, '@CERT_RC@': chain[0][1], '@M4_N@': '%s / %s' % w4[0][1:], '@CERT_RECORD@': rec.name,
        '@SCAN@': scan.name, '@SCAN_TEXT@': text(scan_text).strip(), '@FORMAL_RATE@': '%.0f' % (F['actions'] / F['seconds']), '@CERT_RATE@': '%.0f' % (C['actions'] / C['seconds']),
        '@FILES@': '\n'.join('%s  %s' % (win(p), sha(p)) for p in files), '@CLAIMS@': '\n'.join(claims)}
s = text(draft)
for k, v in fill.items():
    if k not in s:
        raise SystemExit('placeholder missing ' + k)
    s = s.replace(k, v)
if re.search(r'@[A-Z0-9_]+@', s):
    raise SystemExit('left: %s' % re.findall(r'@[A-Z0-9_]+@', s))
body = s.split('```claims')[0]
tags = set(re.findall(r'\[([CN]\d+)\]', body))
print('claims without a tag:', sorted(used_ids - tags), '| tags without a claim:', sorted(tags - used_ids))
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('OUT', out, sha(out))
