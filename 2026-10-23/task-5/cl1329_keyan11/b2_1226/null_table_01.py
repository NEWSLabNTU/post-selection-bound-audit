"""Per-seed table of the batch-2 geometric null model (research 11, 2026-12-26; PC only).
Reads the saved ssh outputs of the status script (look_03.sh) given as arguments, takes the merge lines
'merge_<M>.txt:NULL <M> <seed> <menu> <shape> windows=.. null_mean=.. actual_mean=.. ratio=.. spearman=..' and
'merge_<M>.txt:TIGHT <M> <seed> <max> r_mean=.. tri_over_1e-3=.. tri_excess_max=..' for NDPNet, AutoBot and Wayformer
(DenseTNT has no such line: its numbers stay in its restricted file), and writes one new Markdown file (exclusive
create) with one row per model, seed, menu and shape, values copied as printed and rounded for display (null and actual
mean 3 decimals in mm, ratio 4, Spearman 3).  Each model must appear with 3 seeds x 3 menus x 3 shapes = 27 rows and
3 TIGHT lines, from exactly one source file, else nothing is written.
usage: python -I -B null_table_01.py <out.md> <Model>=<look_03_callNN.txt> [...]  (lines of a model are taken from its own file only)"""
import hashlib
import re
import sys

MODELS = ('NDPNet', 'AutoBot', 'Wayformer')
SEEDS = ('20261006', '20261007', '20261008')
MENUS = ('all', 'maxdisp', 'rep8')
SHAPES = ('linear', 'constant', 'square')
NUL = re.compile(r'^merge_(\w+)\.txt:NULL (\w+) (2026100[678]|mean) (all|maxdisp|rep8) (linear|constant|square) '
                 r'windows=(\d+|NA) null_mean=(\S+) actual_mean=(\S+) ratio=(\S+) spearman=(\S+)$')
TIG = re.compile(r'^merge_(\w+)\.txt:TIGHT (\w+) (2026100[678]) (\S+) r_mean=(\S+) tri_over_1e-3=(\d+) tri_excess_max=(\S+)$')


def main(out, srcs):
    rows, tig, mean, where = {}, {}, {}, {}
    for arg in srcs:
        want, p = arg.split("=", 1)
        assert want in MODELS
        raw = open(p, 'rb').read()
        for line in raw.decode('gbk', errors='strict').splitlines():
            m = NUL.match(line)
            if m:
                a, b, sd, menu, shape = m.group(1, 2, 3, 4, 5)
                assert a == b and a in MODELS, line
                if a != want:
                    continue
                where.setdefault(a, set()).add(p)
                key = (a, sd, menu, shape)
                tgt = mean if sd == 'mean' else rows
                assert key not in tgt, ('repeated', key)
                tgt[key] = m.group(6, 7, 8, 9, 10)
                continue
            m = TIG.match(line)
            if m:
                a, b, sd = m.group(1, 2, 3)
                assert a == b and a in MODELS, line
                if a != want:
                    continue
                assert (a, sd) not in tig
                tig[a, sd] = m.group(4, 5, 6, 7)
    models = [x for x in MODELS if x in where]
    for a in models:
        assert len(where[a]) == 1, (a, where[a])
        assert all((a, s, mn, sh) in rows for s in SEEDS for mn in MENUS for sh in SHAPES), a
        assert all((a, 'mean', mn, sh) in mean for mn in MENUS for sh in SHAPES), a
        assert all((a, s) in tig for s in SEEDS), a
    f3 = lambda x: '%.3f' % float(x)
    f4 = lambda x: '%.4f' % float(x)
    L = ['# 几何零模型逐颗表（事后描述，非登记结果）', '',
         '由 null_table_01.py 从下列状态输出逐行抄出，只做显示取位（均值 3 位小数，毫米；比 4 位；秩相关 3 位）。', '']
    for a in models:
        L.append('- %s：`%s`' % (a, sorted(where[a])[0].replace('/', '\\')))
    L.append('')
    for a in models:
        L += ['## %s' % a, '',
              '| 颗 | 菜单 | 形状 | 窗数 | 零模型均值 | 实际上界均值 | 比 | 逐窗秩相关 |',
              '|---|---|---|---|---|---|---|---|']
        for s in SEEDS:
            for mn in MENUS:
                for sh in SHAPES:
                    w, nm, am, r, sp = rows[a, s, mn, sh]
                    L.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % (s, mn, sh, w, f3(nm), f3(am), f4(r),
                                                                          '%.3f' % float(sp)))
        for mn in MENUS:
            for sh in SHAPES:
                w, nm, am, r, sp = mean[a, 'mean', mn, sh]
                L.append('| 三颗均值 | %s | %s | — | %s | %s | %s | — |' % (mn, sh, f3(nm), f3(am), f4(r)))
        L += ['', '| 颗 | 紧性最大值 | r 均值（毫米） | 三角超 1e-3 的个数 | 三角超出最大值 |', '|---|---|---|---|---|']
        for s in SEEDS:
            t = tig[a, s]
            L.append('| %s | %s | %s | %s | %s |' % (s, '%.7f' % float(t[0]), f3(t[1]), t[2], t[3]))
        L.append('')
    data = ('\n'.join(L) + '\n').encode('utf-8')
    with open(out, 'xb') as f:
        f.write(data)
    print('WROTE', out, len(data), hashlib.sha256(data).hexdigest(), 'models', ','.join(models))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2:]))
