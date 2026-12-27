"""REPORT_DRAFT_r3.md -> r4 and build_report.py -> build_report_r2.py: the Top-1 detail of 12-24.  Every replaced text must occur exactly once."""
from pathlib import Path


def edit(src, dst, pairs):
    s = Path(src).read_text(encoding='utf-8')
    for a, b in pairs:
        if s.count(a) != 1:
            raise SystemExit('%d times: %r' % (s.count(a), a[:60]))
        s = s.replace(a, b)
    with open(dst, 'x', encoding='utf-8', newline='\n') as f:
        f.write(s)


edit('REPORT_DRAFT_r3.md', 'REPORT_DRAFT_r4.md', [
    ('4. @FULL_CONCLUSION@\n5. 08 的', '4. @FULL_CONCLUSION@\n5. 07 换首选的 3 个动作里，2 个是概率几乎并列；另 1 个是真的变了：原来的首选轨迹自己动了 @ODD_MOVE@ mm，概率从 @ODD_P@ [C84]。没有对它单独做双精度查因，原因没有证实 [N06]。06 换首选的 3 个都是几乎并列 [C85]。\n6. 08 的'),
    ('- 差：两份账各取自己的首选，', '换了首选的 6 个动作（明细程序只读首选差超过 0.1 mm 的窗，个数和上表一致 [C83][C85]）：\n\n@CHANGED_TABLE@\n\n- 换了首选时，“首选差”是两条不同候选之间的距离，不是同一条轨迹动了这么多 [N10]。\n- 窗 @ODD_WIN@ 那个动作不是并列。核对组里超过 1 mm 的动作，折线选择全都变了 [C76][C77][C78]，它很可能也是这样；这是推断 [N06]。\n- 全量比较里超过 1 mm 的动作，没有逐个查因，两颗都是 [N06]。\n- 差：两份账各取自己的首选，'),
    ('程序先在两颗的 K6b、K5、K6a 六组核对账上跑过，个数和已有结果全部一致 [C67][C70]。', '程序先在两颗的 K6b、K5、K6a 六组核对账上跑过，个数和已有结果全部一致 [C67][C70]。明细程序是 [C86]，只发过一次 [C87]。'),
])
edit('build_report.py', 'build_report_r2.py', [
    ('"""Fill REPORT_DRAFT_r3.md from', '"""r2 of build_report.py: adds the Top-1 detail record.  Fill REPORT_DRAFT_r4.md from'),
    ("REPORT_DRAFT_r3.md'\n", "REPORT_DRAFT_r4.md'\n"),
    ("rows = [('首选换了的动作', 'top1_changes', n), ", "p2 = lambda v: '%.2g' % v if v >= 1e-3 else '%.1e' % v\nrows = [('首选换了的动作', 'top1_changes', n), ('　换了的动作里，正式账前两名概率差最大', 'top1_change_largest_margin', p2), "),
    ("('全部 64 条最大差（mm）', 'all64_max_mm', mm)]", "('全部 64 条最大差（mm）', 'all64_max_mm', mm), ('任一条轨迹的概率最大差', 'probs_max_abs', p2)]"),
    ("J = X / 'records/JUDGE07_s07_wait_02.txt'\n", """det = R / 's07_s06_detail_top1_01.txt'
part = re.split(r'(?m)^== seed (0[67])$', text(det))
acts = {part[i]: [json.loads(x) for x in re.findall(r'(?m)^ACTION (\\{.+\\})$', part[i + 1])] for i in (1, 3)}
moved = [('07', z) for z in acts['07'] if z['changed']] + [('06', z) for z in acts['06'] if z['changed']]
if len(moved) != a['top1_changes'] + b['top1_changes'] or abs(max(z['margin'][0] for s, z in moved if s == '07') - a['top1_change_largest_margin']) > 1e-12 \\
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
"""),
    ("c_out('C82', rec, r' FULL_EXIT 0$', 2)\n", """c_out('C82', rec, r' FULL_EXIT 0$', 2)
c_line('C83', det, 'DETAIL formal_vs_certificate_s07 AGREES_WITH_FULL')
c_line('C84', det, '"window": "%s"' % o['window'], count=2)
c_line('C85', det, 'DETAIL formal_vs_certificate_s06 AGREES_WITH_FULL')
c_sha('C86', X / 'detail_top1/detail_top1.py')
c_sha('C87', X / 'detail_top1/START_DETAIL_TOP1.sh')
"""),
    ("('N07', '执行过程的记述')", "('N06', '说明哪些动作没有查过原因；推断和已证实分开写'), ('N07', '执行过程的记述')"),
    ("t7, t6, rec, scan]\n", "t7, t6, rec, X / 'detail_top1/detail_top1.py', X / 'detail_top1/START_DETAIL_TOP1.sh', det, scan]\n"),
    ("fill = {'@FULL_TABLE@'", "fill = {'@CHANGED_TABLE@': '\\n'.join(ctab), '@ODD_MOVE@': '%.1f' % o['first_number_moved_mm'], '@ODD_P@': '%.3f 变成 %.3f' % (o['p_formal'][0], o['p_certificate'][0]), '@ODD_WIN@': '`%s`' % o['window'][:8],\n        '@FULL_TABLE@'"),
])
print('ok')
