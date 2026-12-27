"""The table of stops for the delivery, from the readers' rows (rows/A..F.json), my corrections (FIX.json) and the machine list.
Usage: make_table47.py <rows folder> <FIX.json> <STOPS_WITH_TRACE.tsv> <code folder> <out.md> <out.tsv>
FIX.json: {"set": {id: {field: value}}, "drop": [], "add": [entries]}. Every machine row must lie in exactly one entry; every quoted place is looked up in the code."""
import collections
import csv
import json
import sys
from pathlib import Path

rows, fix, table, code, out, full = map(Path, sys.argv[1:])
E = [e for k in 'ABCDEF' for e in json.loads((rows / (k + '.json')).read_text('utf-8'))]
F = json.loads(fix.read_text('utf-8'))
by = {e['id']: e for e in E}
assert len(by) == len(E), 'an id stands twice'
for i, v in F['set'].items():
    by[i].update(v)
E += F['add']
R = list(csv.reader(open(table, encoding='utf-8'), delimiter='\t'))[1:]
have = collections.Counter(m for e in E for m in e['members'])
want = {'%s:%s' % (r[0], r[1]) for r in R}
print('machine rows', len(R), 'different places', len(want), '| in no entry', sorted(want - set(have))[:20], '| in two', [m for m, n in have.items() if n > 1][:20], '| not in the machine list', sorted(set(have) - want)[:20])
text = {}
def line(m):
    f, n = m.rsplit(':', 1)
    if f not in text:
        text[f] = (code / f).read_text('utf-8').split('\n')
    return text[f][int(n) - 1].strip()
def places(ms):
    g = collections.OrderedDict()
    for m in sorted(ms, key=lambda m: (m.rsplit(':', 1)[0], int(m.rsplit(':', 1)[1]))):
        f, n = m.rsplit(':', 1)
        g.setdefault(f, []).append(n)
    return '；'.join('`%s:%s`' % (f, '、'.join(n)) for f, n in g.items())
cell = lambda s: ' '.join(str(s).replace('|', '／').replace('{{', '{ {').split())
part = collections.OrderedDict(after_open='开标签以后，这一颗', joint='合并一步', acceptance='验收')
say = []
for key, title in part.items():
    es = [e for e in E if e['reached'] == key and e['kind'] in ('LABEL', 'LEDGER', 'BOTH')]
    say.append('### %s（%d 条）\n\n|号|在哪一行；条件|登记出处|停下的是什么；人能怎么接|那时主结果；依赖不依赖|取决于|不碰标签能不能先查；查了什么|\n|---|---|---|---|---|---|---|' % (title, len(es)))
    for e in es:
        say.append('|%s|%s：%s。%s|%s|%s；%s|%s；%s|%s|%s；%s|' % tuple(map(cell, (e['id'], places(e['members'] or e['places']), '`' + str(e['condition']).replace('`', "'") + '`', e['meaning'], e['source'], e['stops'], e['way_on'],
                   e['main_state'], e['main_depends'], dict(LABEL='标签', LEDGER='账本', BOTH='两样都有')[e['kind']], e['label_free'], e['checked']))))
    say.append('')
out.write_text('# 开标签以后会停的检查，长表\n\n短表在交付的附表里，编号相同。条件照抄程序；磁盘、内存、进程和程序自查的行只在 STOPS_FINAL.tsv 里。\n\n' + '\n'.join(say), 'utf-8', newline='\n')
where = {m: e for e in E for m in e['members']}
with open(full, 'w', encoding='utf-8', newline='') as g:
    w = csv.writer(g, delimiter='\t', lineterminator='\n')
    w.writerow('file line function kind text ran_in deciding_line entry reached depends_on stops main_state label_free'.split())
    for r in R:
        e = where.get('%s:%s' % (r[0], r[1]), {})
        w.writerow(r + [e.get(k, '?') for k in ('id', 'reached', 'kind', 'stops', 'main_state', 'label_free')])
print('entries', len(E), dict(collections.Counter((e['reached'], e['kind']) for e in E)))
