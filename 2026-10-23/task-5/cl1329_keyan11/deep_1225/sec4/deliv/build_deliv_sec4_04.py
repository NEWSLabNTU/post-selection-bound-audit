"""Own tool (research 11, 2026-12-25): fill the section-4 delivery draft from the saved 241 read of deep_sec4_01.py.
Replaces {{T_ITEM1}}, {{T_ITEM2}}, {{T_ITEM3}}, {{T_ITEM4}}, {{T_ITEM5}}, {{T_CHECKS}} with tables built from the NDPNet,
AutoBot and Wayformer lines of the read (one output claim per displayed line, bound to the unrounded values; '|' in arm
names is matched by '.'), and {{CLAIMS}} with the base claims file plus the generated claims.  Reads no DenseTNT value:
a line naming DenseTNT in the read stops the builder (the program sends those to its 0600 file), except its load time, its
fold check (yes/no, no number) and the probe lines.  v02 (from build_deliv_sec4_01.py): that fold-check exception added.
v03 (from v02): a displayed line carrying a full 64-hex digest gets a line claim (line number in the read) instead of
an output claim, because the commit gate binds digests through sha or line claims.
v04 (from v03): in the displayed check lines a full digest is shortened to its first 8 hex digits (the commit gate
refuses a full digest on a line without a sha claim or its own path); the line claim keeps the whole line.
Display: gains and bands in mm with 2 decimals, ratios and shares with 3; band ends rounded outward.
Leaves {{NOW}} for the gate.
usage: python -I -B build_deliv_sec4_04.py <draft> <sec4 read> <claims base> <out> <first claim number>"""
import math
import os
import re
import sys

T5 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
CELLS = ('NDPNet', 'AutoBot', 'Wayformer')
SUP = (('own', '各自可替换窗'), ('common', '共同 3,247 窗'))
ARMS = ('S|F0', 'N6|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6-1se', 'C|F0', 'CG|F0', 'M1')
SEEDS = ('20261006', '20261007', '20261008')


def rel(p):
    a = os.path.abspath(p)
    if not a.lower().startswith(T5.lower() + os.sep):
        raise SystemExit('STOP path outside T5: ' + p)
    return 'T5\\' + a[len(T5) + 1:].replace('/', '\\')


def esc(s):
    return re.escape(s).replace('\\ ', ' ').replace('\\|', '.').replace('|', '.')


def num(s):
    return None if s == 'NA' else float(s)


def r(x, d):
    if x is None:
        return 'NA'
    return ('%.' + str(d) + 'f') % x


def band(s, d):
    if s == 'NA':
        return 'NA'
    lo, hi = (float(x) for x in s.split(','))
    f = 10 ** d
    return '[%s, %s]' % (r(math.floor(lo * f) / f, d), r(math.ceil(hi * f) / f, d))


class Doc:
    def __init__(self, path, first):
        self.path, self.n, self.claims, self.lines = rel(path), first, [], {}

    def claim(self, line):
        tag = 'C%d' % self.n
        self.n += 1
        at = [i for i, x in enumerate(self.lines) if x == line]
        if re.search(r'[0-9a-f]{64}', line) and len(at) == 1 and '|' not in line and '"' not in line:
            # a line carrying a full digest gets a line claim (the gate binds digests through sha/line claims)
            self.claims.append('%s | line | %s | %d | contains "%s"' % (tag, self.path, at[0] + 1, line))
        else:
            self.claims.append('%s | output | %s | regex ^%s$ | exactly 1' % (tag, self.path, esc(line)))
        return '[%s]' % tag


def main(argv):
    draft, rd, base, out, first = argv
    text = open(draft, encoding='utf-8').read()
    raw = open(rd, 'rb').read()
    try:
        lines = raw.decode('utf-8')
    except UnicodeDecodeError:
        lines = raw.decode('gbk')
    lines = [x for x in lines.replace('\r', '').splitlines()]
    doc = Doc(rd, int(first))
    doc.lines = lines
    for x in lines:
        if 'DenseTNT' in x and not x.startswith('LOADED DenseTNT seconds') and not x.startswith('PROBE refused') \
                and not x.startswith('FOLD_CELL DenseTNT source=record_column equal_to_womd_fold_v1_by_seed='):
            raise SystemExit('STOP a DenseTNT line in the read: ' + x.split(' ')[0])
    get = {}
    for x in lines:
        k = x.split(' ')
        if k[0] in ('S1_H', 'S1_B', 'S2_SEL', 'S3_OOF'):
            get[(k[0], k[1], k[2])] = x
        elif k[0] == 'S1_ARM':
            get[(k[0], k[1], k[2], k[3])] = x
        elif k[0] in ('S1_PROP', 'S2_CHECK', 'S1_WFCOLS'):
            get[(k[0], k[1], k[2]) + ((k[3],) if k[0] == 'S1_PROP' else ())] = x
        elif k[0] == 'S5_RATE':
            get[(k[0], k[1], k[2], k[3])] = x
        elif k[0] == 'S4_PAIR':
            get[(k[0], k[1], k[2])] = x
        elif k[0] in ('S4_COMMON', 'S4_MENU', 'S0_CELL', 'FOLD_CELL'):
            get[(k[0], k[1])] = x
        elif k[0] in ('FOLD', 'MATRIX', 'COMMON', 'OPEN_CHECK', 'DT_FILE', 'DONE', 'DRAWS'):
            get[(k[0],)] = x
    kv = lambda x: dict(t.split('=', 1) for t in x.split(' ') if '=' in t)
    # item 1
    t1 = ['| 臂 | ' + ' | '.join('%s %s' % (c, s) for c in CELLS for _, s in SUP) + ' |',
          '|---|' + '---|' * (len(CELLS) * len(SUP))]
    row = ['事后上界 H（mm）']
    for c in CELLS:
        for s, _ in SUP:
            x = get[('S1_H', c, s)]
            d = kv(x)
            row.append('%s %s；n=%s %s' % (r(num(d['H']), 2), band(d['A95'], 2), d['n'], doc.claim(x)))
    t1.append('| ' + ' | '.join(row) + ' |')
    row = ['校准增益 B（mm）']
    for c in CELLS:
        for s, _ in SUP:
            x = get[('S1_B', c, s)]
            d = kv(x)
            row.append('%s %s %s' % (r(num(d['B']), 2), band(d['A95'], 2), doc.claim(x)))
    t1.append('| ' + ' | '.join(row) + ' |')
    for a in ARMS:
        row = [a.replace('|', '(').replace('F0', 'F0)') if '|' in a else a]
        for c in CELLS:
            for s, _ in SUP:
                x = get[('S1_ARM', c, s, a)]
                d = kv(x)
                row.append('%s %s；比 %s %s %s' % (r(num(d['gain']), 2), band(d['A95'], 2), r(num(d['ratio_to_H']), 3),
                                                  band(d['ratio_A95'], 3), doc.claim(x)))
        t1.append('| ' + ' | '.join(row) + ' |')
    # item 2
    t2 = ['| 格 | 支持 | 选中替换的增益（mm） | 除以事后上界 |', '|---|---|---|---|']
    for c in CELLS:
        for s, sn in SUP:
            x = get[('S2_SEL', c, s)]
            if ' NA record_holds_no_S_choice' in x:
                t2.append('| %s | %s | 记录未存 S 选中的编号 %s | NA |' % (c, sn, doc.claim(x)))
                continue
            d = kv(x)
            t2.append('| %s | %s | %s %s | %s %s %s |' % (c, sn, r(num(d['gain']), 2), band(d['A95'], 2),
                                                          r(num(d['ratio_to_H']), 3), band(d['ratio_A95'], 3),
                                                          doc.claim(x)))
    # item 3
    t3 = ['| 格 | 支持 | S 减折外选出的直接修正（mm） | 改用本折自选 | 各折选的（折 0–4） |', '|---|---|---|---|---|']
    for c in CELLS:
        for s, sn in SUP:
            x = get[('S3_OOF', c, s)]
            d = kv(x)
            t3.append('| %s | %s | %s %s | %s（不变大：%s） | %s %s |' % (
                c, sn, r(num(d['S_minus_oof']), 2), band(d['A95'], 2), r(num(d['in_fold']), 2),
                '是' if d['in_fold_not_larger'] == 'yes' else '否', d['arms'].replace('|', '/'), doc.claim(x)))
    # item 4
    t4 = ['| 甲 → 乙 | 窗 | 甲的键在乙菜单里 | 赢家相同的占比 | 照搬后留下的比例 |', '|---|---|---|---|---|']
    for a in CELLS:
        for b in CELLS:
            if a == b:
                continue
            x = get[('S4_PAIR', a, b)]
            d = kv(x)
            t4.append('| %s → %s | %s | %s / %s | %s（%s / %s） | %s %s |' % (
                a, b, d['windows'], d['A_keys_in_B_menu'], d['A_keys'], r(num(d['same_share']), 3), d['same_winner'],
                d['both_winners'], r(num(d['retained']), 3), doc.claim(x)))
    x = get[('S4_COMMON', 'NDPNet_AutoBot_Wayformer')]
    d = kv(x)
    t4.append('')
    t4.append('三个模型共用一个动作：共同最优之和 %s mm，分开最优之和 %s mm，比 %s；没有共同键的窗 %s %s' % (
        r(num(d['common_sum']), 1), r(num(d['separate_sum']), 1), r(num(d['ratio']), 3), d['no_shared_key_windows'],
        doc.claim(x)))
    menus = []
    for c in CELLS:
        x = get[('S4_MENU', c)]
        menus.append('%s 重复键的窗 %s %s' % (c, kv(x)['windows_with_repeated_keys'], doc.claim(x)))
    t4.append('')
    t4.append('；'.join(menus) + '。')
    # item 5
    t5 = ['| 格 | 颗 | 臂 | 精确数（来源） | 下界（增量非零） | 可替换窗 | 差 | 下界里落在可替换窗外的 |', '|---|---|---|---|---|---|---|---|']
    kind = {'flag': '逐窗标志', 'aggregate': '汇总计数', 'none': '无'}
    for c in CELLS:
        for sd in SEEDS:
            for arm in ('S', 'N6'):
                x = get[('S5_RATE', c, sd, arm)]
                d = kv(x)
                t5.append('| %s | %s | %s | %s（%s） | %s | %s | %s | %s %s |' % (
                    c, sd, arm, d['exact'], kind[d['exact_kind']], d['lower'], d['repl'], d['gap'],
                    d['lower_outside_repl'], doc.claim(x)))
    # checks
    tc = []
    for c in CELLS:
        for sd in SEEDS:
            for arm in ('S', 'N6'):
                x = get[('S1_PROP', c, sd, arm)]
                d = kv(x)
                tc.append('- 第 1 项性质 %s %s %s：超差窗 %s，最大差 %s mm，必败例 %s %s' % (
                    c, sd, arm, d['over_tol'], d['max_abs_mm'], '报出' if d['mustfail'] == 'DETECTED' else '漏报',
                    doc.claim(x)))
            if c != 'Wayformer':
                x = get[('S2_CHECK', c, sd)]
                d = kv(x)
                tc.append('- 第 2 项不等式 %s %s：超过上界的窗 %s；加上校准增益后超过的窗 %s %s' % (
                    c, sd, d['sel_over_H'], d['sel_plus_B_over_H'], doc.claim(x)))
            else:
                x = get[('S1_WFCOLS', c, sd)]
                d = kv(x)
                tc.append('- Wayformer %s 两套列对照：arms 的 N6 对 duals 的 W4 最大差 %s，arms 的 S 对 duals 的 W1 最大差 %s %s' % (
                    sd, d['arms_N6_vs_duals_W4_max'], d['arms_S_vs_duals_W1_max'], doc.claim(x)))
    for key in (('FOLD',), ('FOLD_CELL', 'NDPNet'), ('FOLD_CELL', 'AutoBot'), ('FOLD_CELL', 'Wayformer'), ('MATRIX',),
                ('COMMON',), ('OPEN_CHECK',), ('DT_FILE',), ('DONE',)):
        x = get[key]
        # v04: a full 64-hex digest is shown as its first 8 hex digits; the claim binds the whole line
        tc.append('- `%s` %s' % (re.sub(r'([0-9a-f]{8})[0-9a-f]{56}', '\\1…', x), doc.claim(x)))
    for k, v in (('{{T_ITEM1}}', t1), ('{{T_ITEM2}}', t2), ('{{T_ITEM3}}', t3), ('{{T_ITEM4}}', t4), ('{{T_ITEM5}}', t5),
                 ('{{T_CHECKS}}', tc)):
        if text.count(k) != 1:
            raise SystemExit('STOP placeholder ' + k)
        text = text.replace(k, '\n'.join(v))
    b = open(base, encoding='utf-8').read().rstrip('\n')
    if text.count('{{CLAIMS}}') != 1:
        raise SystemExit('STOP placeholder {{CLAIMS}}')
    text = text.replace('{{CLAIMS}}', b + '\n' + '\n'.join(doc.claims))
    if re.search(r'\{\{(?!NOW\}\})', text):
        raise SystemExit('STOP placeholder left')
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('BUILT', os.path.basename(out), 'claims_generated', len(doc.claims), 'last', 'C%d' % (doc.n - 1))


if __name__ == '__main__':
    main(sys.argv[1:])
