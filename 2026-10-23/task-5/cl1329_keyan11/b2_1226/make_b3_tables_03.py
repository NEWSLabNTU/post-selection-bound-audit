"""Batch 3 delivery helper, version 03 (02 is 1476a97e..., kept; 03 shows 64-hex digests in the tables as 8 hex + an ellipsis, the claims keep them whole) (research 11, 2026-12-26): turn the saved read-back of item 4 part B (look_item4b_02_done.txt,
run item4b01, read-back #12675) into Markdown tables and the matching claims lines.  Same rules and helpers as
make_b2_tables_01.py (imported, kept unchanged): every number is copied from one output line; points rounded half-up,
band ends outward; one claim per source line; a line with '|' is bound by a whole-line regex with '.' for '|';
DenseTNT lines are refused (they never reach the read-back).
usage: python -I -B make_b3_tables_01.py <readback> <readback path as written in claims> <first claim number>
       <out tables .md> <out claims .txt>"""
import os
import sys
import re
SHORT = re.compile(r"\b([0-9a-f]{8})[0-9a-f]{56}\b")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_b2_tables_01 as M  # noqa: E402

LCELLS = ('NDPNet', 'AutoBot')
LQ = (('E', '原生误差 E'), ('B', '校准增益 B'), ('inc:C|F0', 'C(F0) 增量'), ('inc:CG|F0', 'CG(F0) 增量'),
      ('inc:N6|F0', 'N6 增量'), ('inc:M1', 'M1 增量'), ('inc:S|F0', 'S 增量'), ('S-CG|F0', 'S 减 CG(F0)'))
GCELLS = ('NDPNet', 'AutoBot', 'Wayformer')
SUPS = (('all', '全部窗'), ('own', '本格可替换窗'))


def only(S, test, what):
    hits = [i for i, x in enumerate(S.lines, 1) if test(x)]
    if len(hits) != 1:
        raise SystemExit('STOP %d lines for %s' % (len(hits), what))
    return hits[0], S.lines[hits[0] - 1]


def main(argv):
    S = M.Src(argv[1], argv[2], int(argv[3]))
    md = []
    put = md.append

    # ---------------------------------------------------------------- inputs and checks
    put('### 表 B3-1　速度输入与核对（第二节问一、问二；只读，不读真值）\n')
    put('| 项 | 读数 | 出处 |')
    put('|---|---|---|')
    for pre, name in (('I4B_K31 ', 'NDPNet、DenseTNT 拟合的速度输入 k31_a.jsonl（栏 speed）'),
                      ('I4B_AB_COLUMN ', 'AutoBot 部署拟合传给窗表的那一栏（静态读 features.py，不运行）'),
                      ('I4B_AB_HIST ', 'AutoBot 历史特征表（只留 scenario_id 与该栏）'),
                      ('I4B_SPEED_SAME ', 'k31 速度与 AutoBot v0 逐窗比较（描述）')):
        ln, tx = S.find(pre)
        put('| %s | `%s` | [%s] |' % (name, tx[len(pre):], S.bind(ln)))
    for cell in ('NDPNet', 'AutoBot'):
        for sd in ('20261006', '20261007', '20261008'):
            ln, tx = S.find('I4B_CHECK %s %s ' % (cell, sd))
            put('| 条件四，%s %s：P3 三档窗数，存的对重算 | `%s` | [%s] |' % (
                cell, sd, tx[len('I4B_CHECK %s %s ' % (cell, sd)):], S.bind(ln)))
    ln, tx = S.find('I4B_CHECK AutoBot ten_layers ')
    put('| 条件四，AutoBot 十层窗数 | 未核：`%s` | [%s] |' % (tx[len('I4B_CHECK AutoBot '):], S.bind(ln)))
    for sd in ('20261006', '20261007', '20261008'):
        ln, tx = S.find('I4B_AB_N6LAYERS %s ' % sd)
        put('| AutoBot %s 记录里与层有关的项（层数，非窗数） | `%s` | [%s] |' % (sd, tx[len('I4B_AB_N6LAYERS %s ' % sd):],
                                                                    S.bind(ln)))
    ln, tx = S.find('I4B_SPEED Wayformer ')
    put('| Wayformer | `%s` | [%s] |' % (tx[len('I4B_SPEED Wayformer '):], S.bind(ln)))
    put('')

    # ---------------------------------------------------------------- layer counts and cuts
    put('### 表 B3-2　十层的窗数与切点（每窗用所在外折的那套切点；m/s）\n')
    put('| 格 | 各层窗数（v0…v9） | 各层可替换窗数 | 切点若含外折会换层的窗数 | 出处 |')
    put('|---|---|---|---|---|')
    for cell in LCELLS:
        ln, tx = S.find('I4B_LAYERS %s ' % cell)
        p = M.kv(tx)
        put('| %s | %s | %s | %s | [%s] |' % (cell, M.get(p, 'counts'), M.get(p, 'replaceable_counts'),
                                           M.get(p, 'moved_if_the_cuts_included_the_outer_fold'), S.bind(ln)))
    put('')
    put('| 格 | 外折 | 定切点的窗数 | 九个切点（四位小数，四舍五入） | 出处 |')
    put('|---|---|---|---|---|')
    for cell in LCELLS:
        for a in range(5):
            ln, tx = S.find('I4B_CUTS %s fold=%d ' % (cell, a))
            p = M.kv(tx)
            cuts = ', '.join(M.pt(c, 4) for c in M.get(p, 'cuts').split(','))
            put('| %s | %d | %s | %s | [%s] |' % (cell, a, M.get(p, 'eligible'), cuts, S.bind(ln)))
    put('')

    # ---------------------------------------------------------------- per-layer table
    put('### 表 B3-3　十层分表（mm；点 [A95]，同一张重抽表；增量都是相对校准）\n')
    for cell in LCELLS:
        put('**%s**\n' % cell)
        put('| 层 | 窗数 | ' + ' | '.join(n for _, n in LQ) + ' | 出处 |')
        put('|' + '---|' * (len(LQ) + 3))
        for k in range(10):
            ln, tx = S.find('I4B_LAYER %s v%d ' % (cell, k))
            p = M.kv(tx)
            row = ['v%d' % k, M.get(p, 'n')] + [M.pb(p, key) for key, _ in LQ] + ['[%s]' % S.bind(ln)]
            put('| ' + ' | '.join(row) + ' |')
        put('')

    # ---------------------------------------------------------------- menus
    put('### 表 B3-4　S 与 S_donor 的菜单（NDPNet；供体用 T1 拟合自己的函数与参数）\n')
    ln, tx = S.find('I4B_MENU NDPNet ')
    p = M.kv(tx)
    put('| 可替换窗 | 有供体 | 无供体 | 本窗菜单动作数均值 | 供体菜单动作数均值 | 两者动作数不同的窗 | 供体都可替换 | 出处 |')
    put('|---|---|---|---|---|---|---|---|')
    put('| %s | %s | %s | %s | %s | %s | %s | [%s] |' % (
        M.get(p, 'replaceable'), M.get(p, 'with_donor'), M.get(p, 'without_donor'), M.pt(M.get(p, 'own_actions_mean'), 2),
        M.pt(M.get(p, 'donor_actions_mean'), 2), M.get(p, 'windows_with_different_counts'), M.get(p, 'donor_replaceable'),
        S.bind(ln)))
    ln, tx = S.find('I4B_MENU AutoBot ')
    put('\nAutoBot：`%s` [%s]\n' % (tx[len('I4B_MENU AutoBot '):], S.bind(ln)))

    # ---------------------------------------------------------------- table G pairs
    put('### 表 G 补　组合减 S、组合减修正、两种组合之差（便条第五节第 2 项；mm，配对差 [A95]）\n')
    put('| 格 | 窗 | 修正 | 组合减 S | 组合减修正 | N6 组合减强修正组合 | 出处 |')
    put('|---|---|---|---|---|---|---|')
    for cell in GCELLS:
        for sup, sname in SUPS:
            for corr in (('N6', 'strong') if cell == 'AutoBot' else ('N6',)):
                ln, tx = S.find('I4B_FALLBACK_PAIR %s %s corr=%s ' % (cell, sup, corr))
                p = M.kv(tx)
                last = M.pb(p, 'combN6_minus_combstrong') if corr == 'strong' else '—'
                put('| %s | %s | %s | %s | %s | %s | [%s] |' % (
                    cell, sname, corr, M.pb(p, 'comb_minus_S'), M.pb(p, 'comb_minus_corr'), last, S.bind(ln)))
    put('')

    # ---------------------------------------------------------------- table H action rate
    put('### 表 H 补　三档的 S 出手率（便条第五节第 3 项；本格可替换窗，每窗三颗取均值；点 [A95]）\n')
    put('| 格 | 档 | 窗数 | 替换数范围 | S 出手率 | 出处 |')
    put('|---|---|---|---|---|---|')
    for cell in GCELLS:
        for k in range(3):
            ln, tx = only(S, lambda x: x.startswith('I4_TERCILE %s %d ' % (cell, k)) and ' sact=' in x,
                          'tercile %s %d' % (cell, k))
            p = M.kv(tx)
            put('| %s | %d | %s | %s–%s | %s | [%s] |' % (
                cell, k, M.get(p, 'n'), M.pt(M.get(p, 'nR_min'), 0), M.pt(M.get(p, 'nR_max'), 0), M.pb(p, 'sact', 4),
                S.bind(ln)))
    put('')
    ln, tx = S.find('I4B_AB_OTHER_VS_TERCILE ')
    put('AutoBot 其余可替换窗与三档逐窗对照：`%s` [%s]\n' % (tx[len('I4B_AB_OTHER_VS_TERCILE '):], S.bind(ln)))
    ln, tx = S.find('I4B_AB_STORE_KEYS ')
    put('AutoBot store npz 成员名：`%s` [%s]\n' % (tx[len('I4B_AB_STORE_KEYS '):], S.bind(ln)))

    # ---------------------------------------------------------------- run facts
    put('### 表 B3-5　运行事实\n')
    put('| 项 | 读数 | 出处 |')
    put('|---|---|---|')
    for pre in ('PROGRAM ', 'SELFTEST 18', 'DRAWS ', 'DT_FILE ', 'DONE ', 'OPEN_CHECK ', 'OPEN_FORMAL_V1 ', 'OPEN_SPEED_INPUTS ',
                'DT_CHECK_LINES ', 'RUN_RC '):
        hits = [i for i, x in enumerate(S.lines, 1) if x.startswith(pre)]
        ln = hits[0]
        put('| %s | `%s` | [%s] |' % (pre.strip(), S.lines[ln - 1][:400], S.bind(ln)))
    # probe lines: one count claim over all of them (a probe path may name the DenseTNT folder, which bind refuses)
    probes = [x for x in S.lines if x.startswith('PROBE refused ')]
    cid = 'C%d' % S.n
    S.n += 1
    S.claims.append('%s | output | %s | regex ^PROBE refused / | exactly %d' % (cid, S.cpath, len(probes)))
    for x in probes:
        put('| 拒开例子 | `%s` | [%s] |' % (x[len('PROBE refused '):], cid))
    put('')

    with open(argv[4], 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(SHORT.sub('\\1\u2026', x) for x in md) + '\n')
    with open(argv[5], 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(S.claims) + '\n')
    print('TABLES', argv[4], 'lines', len(md), 'CLAIMS', len(S.claims), 'next', S.n)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
