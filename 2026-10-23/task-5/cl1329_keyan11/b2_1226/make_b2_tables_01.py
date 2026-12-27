"""Batch 2 delivery helper (research 11, 2026-12-26): turn the saved readback of item 4 part A version 03
(look_item4_03_done.txt, run #12663, readback #12664) into Markdown tables and the matching claims lines.

Every number in a table is copied from one output line; points are rounded half-up, band ends outward (low end
down, high end up) at the same number of decimals; each row names the claims that bind its source lines.  A claim
binds the line number and a substring of that line that carries the unrounded numbers; a line with '|' in an arm
name is bound by a whole-line regex with '.' in place of '|'.  DenseTNT lines are never in the readback (they went
to the restricted file only), and this helper refuses a DenseTNT source line.

usage: python -I -B make_b2_tables_01.py <readback> <readback path as written in claims> <first claim number>
       <out tables .md> <out claims .txt>"""
import re
import sys
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_UP

CELLS = ('NDPNet', 'AutoBot', 'Wayformer')
SUPS = (('all', '全部 5,858 窗'), ('own', '本格可替换窗'))
ARMS = (('S|F0', 'S'), ('Sdonor|F0', 'Sdonor'), ('M2', 'M2'), ('N1|F0', 'N1'), ('N2|F0', 'N2'), ('N3|F0', 'N3'),
        ('N4|F0', 'N4'), ('N5|F0', 'N5'), ('N6|F0', 'N6'), ('N6-1se', 'N6-1se'), ('C|F0', 'C(F0)'),
        ('CG|F0', 'CG(F0)'), ('M1', 'M1'))
CAND = ('N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'N6-1se', 'C|F0', 'CG|F0')


class Src:
    def __init__(self, path, cpath, first):
        with open(path, encoding='utf-8') as f:
            self.lines = [x.rstrip('\n') for x in f]
        self.cpath, self.n, self.claims, self.ids = cpath, first, [], {}

    def find(self, prefix):
        hits = [i for i, x in enumerate(self.lines, 1) if x.startswith(prefix)]
        if len(hits) != 1:
            raise SystemExit('STOP %d lines start with %r' % (len(hits), prefix))
        return hits[0], self.lines[hits[0] - 1]

    def bind(self, ln):
        """Claim id for source line ln (one claim per line)."""
        if ln in self.ids:
            return self.ids[ln]
        text = self.lines[ln - 1]
        if 'DenseTNT' in text:
            raise SystemExit('STOP a DenseTNT line was asked for')
        cid = 'C%d' % self.n
        self.n += 1
        if '|' in text:
            pat = re.escape(text).replace('\\|', '.')
            self.claims.append('%s | output | %s | regex ^%s$ | exactly 1' % (cid, self.cpath, pat))
        else:
            self.claims.append('%s | line | %s | %d | contains "%s"' % (cid, self.cpath, ln, text.strip()))
        self.ids[ln] = cid
        return cid


def kv(text):
    """Ordered (key, value) pairs of the tokens with '='."""
    out = []
    for tok in text.split(' '):
        if '=' in tok:
            k, v = tok.split('=', 1)
            out.append((k, v))
    return out


def get(pairs, key, nth=0):
    vals = [v for k, v in pairs if k == key]
    return vals[nth]


def pt(v, d=3):
    if v in ('NA', 'None', 'nan'):
        return 'NA'
    return str(Decimal(v).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


def band(v, d=3):
    if v == 'NA':
        return 'NA'
    lo, hi = v.split(',')
    q = Decimal(1).scaleb(-d)
    return '[%s, %s]' % (Decimal(lo).quantize(q, rounding=ROUND_FLOOR), Decimal(hi).quantize(q, rounding=ROUND_CEILING))


def pb(pairs, key, d=3, nth=0):
    """point [band] where the band is the A95 that follows key."""
    keys = [k for k, _ in pairs]
    idx = [i for i, k in enumerate(keys) if k == key][nth]
    b = pairs[idx + 1][1] if idx + 1 < len(pairs) and pairs[idx + 1][0] == 'A95' else 'NA'
    return '%s %s' % (pt(pairs[idx][1], d), band(b, d))


def main(argv):
    S = Src(argv[1], argv[2], int(argv[3]))
    md = []
    put = md.append

    # ---------------------------------------------------------------- T-A: gains and S minus each arm
    put('### 表 A　各臂对原生的增益，S 减各臂（第二份便条第三节第 1、2 项；mm，点 [A95]；同时带为十条直接修正一起的 95% 同时带）\n')
    for cell in CELLS:
        qs = []
        for sup, _ in SUPS:
            ln, tx = S.find('I4_SMINUS_Q %s %s ' % (cell, sup))
            qs.append('%s q=%s [%s]' % (sup, pt(get(kv(tx), 'q'), 3), S.bind(ln)))
        put('**%s**（同时带倍数：%s）\n' % (cell, '；'.join(qs)))
        put('| 臂 | 增益，全部窗 | 增益，可替换窗 | S 减此臂，全部窗；同时带 | S 减此臂，可替换窗；同时带 | 出处 |')
        put('|---|---|---|---|---|---|')
        for arm, name in ARMS:
            row, cids = [name], []
            for sup, _ in SUPS:
                ln, tx = S.find('I4_ARM %s %s %s ' % (cell, sup, arm))
                row.append(pb(kv(tx), 'gain'))
                cids.append(S.bind(ln))
            for sup, _ in SUPS:
                if arm == 'S|F0':
                    row.append('—')
                    continue
                ln, tx = S.find('I4_SMINUS %s %s %s ' % (cell, sup, arm))
                p = kv(tx)
                sim = get(p, 'SIM95')
                row.append('%s；%s' % (pb(p, 'diff'), '不在十条内' if sim == 'NA' else band(sim)))
                cids.append(S.bind(ln))
            row.append(' '.join('[%s]' % c for c in cids))
            put('| ' + ' | '.join(row) + ' |')
        put('')

    # ---------------------------------------------------------------- T-B: main-table numbers
    put('### 表 B　主表用的数（补充便条第三节第 7 项；点 [A95]）\n')
    put('| 格 | 窗 | 窗数 | 原生误差均值 E (mm) | 校准增益 B (mm) | 上界 H (mm) | 替换数 | 额外前向次数 | S 动作率 | 出处 |')
    put('|---|---|---|---|---|---|---|---|---|---|')
    for cell in CELLS:
        for sup, sname in SUPS:
            row, cids = [cell, sname], []
            for k, d in (('E', 3), ('B', 3), ('H', 3), ('nR', 1), ('extra', 1), ('sact', 4)):
                hits = [i for i, x in enumerate(S.lines, 1) if x.startswith('I4_Q %s %s n=' % (cell, sup))
                        and (' %s=' % k) in x]
                if len(hits) != 1:
                    raise SystemExit('STOP I4_Q %s %s %s' % (cell, sup, k))
                ln = hits[0]
                p = kv(S.lines[ln - 1])
                if len(row) == 2:
                    row.append(format(int(get(p, 'n')), ','))
                row.append(pb(p, k, d))
                cids.append(S.bind(ln))
            row.append(' '.join('[%s]' % c for c in cids))
            put('| ' + ' | '.join(row) + ' |')
    put('')

    # ---------------------------------------------------------------- T-C: M1 minus N6
    put('### 表 C　M1 减 N6（第二份便条第三节第 3 项；mm，点 [A95]）\n')
    put('| 格 | 全部窗 | 可替换窗 | 出处 |')
    put('|---|---|---|---|')
    for cell in CELLS:
        row, cids = [cell], []
        for sup, _ in SUPS:
            ln, tx = S.find('I4_M1N6 %s %s ' % (cell, sup))
            row.append(pb(kv(tx), 'diff'))
            cids.append(S.bind(ln))
        row.append(' '.join('[%s]' % c for c in cids))
        put('| ' + ' | '.join(row) + ' |')
    put('')

    # ---------------------------------------------------------------- T-D: in/out decomposition
    put('### 表 D　进出分解（补充便条第三节第 2 项；S 动作的窗里取原始菜单增益，其余窗记 0，按窗平均；mm，点 [A95]，括号里是与 H 之比）\n')
    put('| 格 | 窗 | S 选中的那一对 | 同一出对象的各进对象均值 | 全部替换均值 | 出处 |')
    put('|---|---|---|---|---|---|')
    for cell in CELLS:
        for sup, sname in SUPS:
            row, cids = [cell, sname], []
            na = [i for i, x in enumerate(S.lines, 1) if x.startswith('I4_IO %s %s NA ' % (cell, sup))]
            if na:
                row += ['记录里没有 S 选中的动作'] * 3
                cids.append(S.bind(na[0]))
            else:
                for k in ('io_c', 'io_o', 'io_a'):
                    ln, tx = S.find('I4_IO %s %s %s=' % (cell, sup, k))
                    p = kv(tx)
                    row.append('%s（%s）' % (pb(p, k), pt(get(p, 'ratio_to_H'), 4)))
                    cids.append(S.bind(ln))
            row.append(' '.join('[%s]' % c for c in cids))
            put('| ' + ' | '.join(row) + ' |')
    put('')

    # ---------------------------------------------------------------- T-E: random m-subsets and single actions
    put('### 表 E　随机取 m 个替换的上界与单个替换（补充便条第三节第 3 项的一部分；mm，点 [A95]，括号里是与 H 之比）\n')
    put('| 格 | 窗 | m=1 | m=3 | m=7 | m=15 | 随机一个替换的均值 | 随机一个为正的比例 | 出处 |')
    put('|---|---|---|---|---|---|---|---|---|')
    for cell in CELLS:
        for sup, sname in SUPS:
            row, cids = [cell, sname], []
            for k in ('rm1', 'rm3', 'rm7', 'rm15', 'r1m'):
                ln, tx = S.find('I4_RAND %s %s %s=' % (cell, sup, k))
                p = kv(tx)
                row.append('%s（%s）' % (pb(p, k), pt(get(p, 'ratio_to_H'), 4)))
                cids.append(S.bind(ln))
            ln, tx = S.find('I4_RAND %s %s r1f=' % (cell, sup))
            row.append(pb(kv(tx), 'r1f', 4))
            cids.append(S.bind(ln))
            row.append(' '.join('[%s]' % c for c in cids))
            put('| ' + ' | '.join(row) + ' |')
    put('')

    # ---------------------------------------------------------------- T-F: mode switch
    put('### 表 F　换了最高分模态的比例（补充便条第三节第 5 项）\n')
    put('| 格 | 颗 | 事后最优对的窗数 | 其中换了模态 | S 动作的窗数 | 其中换了模态 | 出处 |')
    put('|---|---|---|---|---|---|---|')
    for cell in ('NDPNet', 'AutoBot'):
        for sd in ('20261006', '20261007', '20261008'):
            ln, tx = S.find('I4_MODE_SEED %s %s ' % (cell, sd))
            p = kv(tx)
            put('| %s | %s | %s | %s | %s | %s | [%s] |' % (cell, sd, format(int(get(p, 'winners')), ','),
                format(int(get(p, 'winners_mode_changed')), ','), format(int(get(p, 's_acting')), ','),
                format(int(get(p, 's_mode_changed')), ','), S.bind(ln)))
    ln, tx = S.find('I4_MODE Wayformer ')
    put('| Wayformer | — | 记录里没有含义已定的逐动作最高分模态 | | | | [%s] |' % S.bind(ln))
    put('')
    put('| 格 | 窗 | H，换了模态的部分 | H，没换的部分 | S 原始增益，换了模态的部分 | S 原始增益，没换的部分 | 出处 |')
    put('|---|---|---|---|---|---|---|')
    for cell in ('NDPNet', 'AutoBot'):
        for sup, sname in SUPS:
            row, cids = [cell, sname], []
            for k in ('H_ch', 'H_no', 'sel_ch', 'sel_no'):
                ln, tx = S.find('I4_MODESPLIT %s %s %s=' % (cell, sup, k))
                row.append(pb(kv(tx), k))
                cids.append(S.bind(ln))
            row.append(' '.join('[%s]' % c for c in cids))
            put('| ' + ' | '.join(row) + ' |')
    put('')

    # ---------------------------------------------------------------- T-G: fallback
    put('### 表 G　回退组合：修正动作的窗用修正，其余窗用 S（补充便条第三节第 6 项；对校准的增量，mm，点 [A95]）\n')
    put('| 格 | 窗 | 修正 | 组合 | S 单独 | 修正单独 | 出处 |')
    put('|---|---|---|---|---|---|---|')
    for cell in CELLS:
        for sup, sname in SUPS:
            for corr in ('N6', 'strong'):
                hits = [i for i, x in enumerate(S.lines, 1) if x.startswith('I4_FALLBACK %s %s corr=%s ' % (cell, sup, corr))]
                if not hits:
                    continue
                ln = hits[0]
                p = kv(S.lines[ln - 1])
                put('| %s | %s | %s | %s | %s | %s | [%s] |' % (cell, sname, 'N6' if corr == 'N6' else '每折最强直接修正',
                    pb(p, 'comb'), pb(p, 'S_alone'), pb(p, 'corr_alone'), S.bind(ln)))
    put('')

    # ---------------------------------------------------------------- T-H: AutoBot split and terciles
    put('### 表 H　AutoBot 共同窗与其余窗，各格按替换数三分（补充便条第三节第 4 项；mm，点 [A95]）\n')
    put('| 格 | 组 | 窗数 | 替换数范围 | H | W4 (N6) | W2 | W1 (S) | 出处 |')
    put('|---|---|---|---|---|---|---|---|---|')
    for lab, name in (('common', '与另两格共同的窗'), ('other', '其余可替换窗')):
        row, cids = ['AutoBot', name], []
        for q in ('H', 'W4', 'W2', 'W1'):
            hits = [i for i, x in enumerate(S.lines, 1) if x.startswith('I4_ABSPLIT AutoBot %s ' % lab) and (' %s=' % q) in x]
            if len(hits) != 1:
                raise SystemExit('STOP absplit %s %s' % (lab, q))
            ln = hits[0]
            p = kv(S.lines[ln - 1])
            if len(row) == 2:
                row += [format(int(get(p, 'n')), ','), '—']
            row.append(pb(p, q))
            cids.append(S.bind(ln))
        row.append(' '.join('[%s]' % c for c in cids))
        put('| ' + ' | '.join(row) + ' |')
    for cell in CELLS:
        for k in range(3):
            row, cids = [cell, '三分第 %d 层' % (k + 1)], []
            for q in ('H', 'W4', 'W2', 'W1'):
                hits = [i for i, x in enumerate(S.lines, 1) if x.startswith('I4_TERCILE %s %d ' % (cell, k)) and (' %s=' % q) in x]
                if len(hits) != 1:
                    raise SystemExit('STOP tercile %s %d %s' % (cell, k, q))
                ln = hits[0]
                p = kv(S.lines[ln - 1])
                if len(row) == 2:
                    lo, hi = float(get(p, 'nR_min')), float(get(p, 'nR_max'))
                    if lo != int(lo) or hi != int(hi):
                        raise SystemExit('STOP replacement count not whole on line %d' % ln)
                    row += [format(int(get(p, 'n')), ','), '%d 至 %s' % (int(lo), format(int(hi), ','))]
                row.append(pb(p, q))
                cids.append(S.bind(ln))
            row.append(' '.join('[%s]' % c for c in cids))
            put('| ' + ' | '.join(row) + ' |')
    put('')

    # ---------------------------------------------------------------- T-I: AutoBot chosen parameters
    put('### 表 I　AutoBot 各臂每颗每外折选中的参数（第二份便条第三节第 5 项）\n')
    put('岭强度 alpha 五条臂 15 对全是 0.1，表里不再列 [C398][C411]。lam 是尺度，门是阈值 tau [C366]；C 只有 lam；N6 的 p 是步长。门为 NA 的几折，该折有分数的窗全部动作（记录里 acted 等于 S_size，见各行出处）。\n')
    put('| 颗 | 外折 | S：lam，门 | CG(F0)：lam，门 | C(F0)：lam | N6：p，门 | Sdonor：lam，门 | 出处 |')
    put('|---|---|---|---|---|---|---|---|')
    for sd in ('20261006', '20261007', '20261008'):
        for f in range(5):
            row, cids = [sd, str(f)], []
            for arm in ('S|F0', 'CG|F0', 'C|F0', 'N6|F0', 'Sdonor|F0'):
                ln, tx = S.find('I4_PARAM AutoBot %s fold=%d %s ' % (sd, f, arm))
                p = kv(tx)
                if get(p, 'alpha') != '0.1':
                    raise SystemExit('STOP alpha is not 0.1 on line %d' % ln)
                if arm != 'C|F0' and get(p, 'tau') == 'NA' and get(p, 'acted') != get(p, 'S_size'):
                    raise SystemExit('STOP gate NA but not all scored windows acted on line %d' % ln)
                if arm == 'C|F0':
                    row.append(get(p, 'lam'))
                elif arm == 'N6|F0':
                    tau = get(p, 'tau')
                    row.append('%s，%s' % (get(p, 'p'), 'NA' if tau == 'NA' else pt(tau, 3)))
                else:
                    tau = get(p, 'tau')
                    row.append('%s，%s' % (get(p, 'lam'), 'NA' if tau == 'NA' else pt(tau, 3)))
                cids.append(S.bind(ln))
            row.append(' '.join('[%s]' % c for c in cids))
            put('| ' + ' | '.join(row) + ' |')
    ln, tx = S.find('I4_SAME_LAM AutoBot ')
    put('\nS 与 CG(F0) 选了同一个尺度 lam 的（颗，折）对数：%s / 15 [%s]。\n' % (get(kv(tx), 'same_lam_S_CG'), S.bind(ln)))

    # ---------------------------------------------------------------- T-J: AutoBot stored utilities and the pick
    put('### 表 J　AutoBot 每颗每外折各候选臂存下的内折效用与选中的臂（便条 cd49a828 第三节第 2 条条件二）\n')
    put('| 颗 | 外折 | N1 | N2 | N3 | N4 | N5 | N6 | C(F0) | CG(F0) | N6-1se（不进候选） | 选中 | 出处 |')
    put('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for sd in ('20261006', '20261007', '20261008'):
        ln, tx = S.find('I4_STRONG_PICK AutoBot %s ' % sd)
        cid = S.bind(ln)
        p = kv(tx)
        folds = get(p, 'folds').split(',')
        ties = get(p, 'ties').split(',')
        util = tx.split('utilities=', 1)[1].split(';')
        if len(util) != 5 or len(folds) != 5:
            raise SystemExit('STOP utilities on line %d' % ln)
        for f in range(5):
            head, body = util[f].split(':', 1)
            if head != str(f):
                raise SystemExit('STOP fold order on line %d' % ln)
            u = dict(x.split('=', 1) for x in body.split(','))
            cells = [pt(u[a], 3) for a in ('N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'C|F0', 'CG|F0', 'N6-1se')]
            pick = folds[f].replace('|F0', '(F0)') if folds[f] in ('C|F0', 'CG|F0') else folds[f].replace('|F0', '')
            put('| %s | %d | %s | %s%s | [%s] |' % (sd, f, ' | '.join(cells), pick,
                                                    '' if ties[f] == '1' else '（并列 %s）' % ties[f], cid))
    put('')

    # ---------------------------------------------------------------- T-K: changed item 3, AutoBot
    put('### 表 K　每外折取内折效用最高的直接修正，在该外折上的增量，与 S 配对（补充便条第三节改的一项；AutoBot；mm，点 [A95]）\n')
    put('| 窗 | S 减它 | 它对校准的增量 | 出处 |')
    put('|---|---|---|---|')
    for sup, sname in SUPS:
        ln, tx = S.find('I4_STRONG AutoBot %s ' % sup)
        p = kv(tx)
        put('| %s | %s | %s | [%s] |' % (sname, pb(p, 'S_minus_strong'), pb(p, 'strong_inc'), S.bind(ln)))
    put('')

    with open(argv[4], 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(md) + '\n')
    with open(argv[5], 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(S.claims) + '\n')
    print('TABLES lines=%d claims=%d next=C%d' % (len(md), len(S.claims), S.n))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
