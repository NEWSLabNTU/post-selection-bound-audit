"""Render the response-table sections of one model from its 241 summary (research 11, 2026-12-25).
Made from ..\\ndp_delivery\\render_ndp_tables_01.py (cb7e15fe..., the NDPNet delivery) with the model, the inputs and
the output folder as arguments, and an owner-only mode for DenseTNT; the tables and their rows are the same.
  mode claims (AutoBot, Wayformer): inputs the summary (digest required) and the structural count output of that
    model's count script on 241; writes into <out dir> (new files only):
      FLAT_<MODEL>_20261225.txt      one line per displayed row: '<seed>::<path> = <unrounded values>' (no '|')
      TABLES_<MODEL>_20261225.md     the tables, every row tagged [Cnn]
      CLAIMS_TABLES_<MODEL>_20261225.txt  the claim lines for those tags
    The flat file is checked by reading it back (round trip).
  mode owner (DenseTNT: "数值只交主线总表（二），不进台账"): input the summary accepted by the owner-only custody
    (resp\\dt_custody\\DenseTNT-resp-r1\\summary.json, digest required); no count output (section 8 and the L/n
    table are left out), no flat file, no claims; writes only TABLES_DENSETNT_20261225.md into <out dir>, a NEW folder
    made owner-only by owner_only.py (protect fresh, then private); prints only the digest and size of that file.
    Nothing of the values is printed.
usage: python -I -B render_model_tables_01.py claims <MODEL> <summary> <summary sha256> <count output> <first claim> <out dir>
       python -I -B render_model_tables_01.py owner DenseTNT <summary> <summary sha256> - 0 <new out dir>
(run from T5 for owner mode)"""
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODE, MODEL, SUMMARY, WANT_SHA, COUNTS, FIRST, OUT = sys.argv[1:8]
assert MODE in ('claims', 'owner') and MODEL in ('AutoBot', 'Wayformer', 'DenseTNT')
assert (MODE == 'owner') == (MODEL == 'DenseTNT')
SUMMARY, OUT = Path(SUMMARY).resolve(), Path(OUT).resolve()
TAG = MODEL.upper()
T5 = Path(r'D:\Codex\2026-10-23\task-5')
REL = 'T5\\' + str(OUT.relative_to(T5)) + '\\'
SEEDS = ('20261006', '20261007', '20261008')
QN = ('最小', '1%', '5%', '25%', '50%', '75%', '95%', '99%', '最大')

sha = lambda b: hashlib.sha256(b).hexdigest()
if sha(SUMMARY.read_bytes()) != WANT_SHA:
    raise SystemExit('HOLD digest summary')
S = json.loads(SUMMARY.read_text(encoding='utf-8'))
if S.get('model') != MODEL:
    raise SystemExit('HOLD model')
if MODE == 'claims':
    COUNTS = Path(COUNTS).resolve()
    REL_COUNTS = 'T5\\' + str(COUNTS.relative_to(T5))
    count_lines = COUNTS.read_text(encoding='utf-8').splitlines()
else:
    count_lines = None
cid = int(FIRST)
flat, claims, md = [], [], []


def get(d, path):
    for k in path.split('/'):
        d = d[k]
    return d


def tag_flat(key, value):
    """Append a flat line and a claim on it; return the tag (owner mode: no flat line, no claim, no tag)."""
    global cid
    if MODE == 'owner':
        return ''
    line = '%s = %s' % (key, json.dumps(value))
    if '|' in line or '\r' in line or '\n' in line:
        raise SystemExit('HOLD bad flat line ' + key)
    flat.append(line)
    t = 'C%02d' % cid
    cid += 1
    claims.append('%s | line | %sFLAT_%s_20261225.txt | %d | contains "%s"' % (t, REL, TAG, len(flat), line))
    return '[%s]' % t


def tag_count(prefix):
    """Claim on the count-output line that starts with prefix (exactly one)."""
    global cid
    hits = [(i, l) for i, l in enumerate(count_lines, 1) if l.startswith(prefix)]
    if len(hits) != 1:
        raise SystemExit('HOLD count line %r: %d' % (prefix, len(hits)))
    i, l = hits[0]
    t = 'C%02d' % cid
    cid += 1
    claims.append('%s | line | %s | %d | contains "%s"' % (t, REL_COUNTS, i, l))
    return '[%s]' % t, l


def g(x):
    if x is None:
        return '—'
    if isinstance(x, int):
        return '{:,}'.format(x)
    if x == 0:
        return '0'
    return '%.4g' % x


def pct(x):
    if x is None:
        return '—'
    if x == 0:
        return '0'
    return '%.4g%%' % (100.0 * x)


seed = lambda s: S['seeds'][s]

# ---------------------------------------------------------------- 1 counts
md.append('### 1. 窗数与动作数\n')
md.append('| 颗 | 窗 | 可替换窗 | 删除动作 | 替换动作 | 未传入的 O 动作 | 没有删除动作的窗 | 依据 |')
md.append('|---|---|---|---|---|---|---|---|')
for s in SEEDS:
    v = [seed(s).get(k) for k in ('windows', 'replaceable_windows', 'deletion_actions', 'replacement_actions',
                                  'o_actions_not_passed', 'windows_without_deletion')]
    t = tag_flat('%s::counts' % s, v)
    md.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % ((s,) + tuple(g(x) for x in v) + (t,)))
md.append('')
if MODE == 'claims':
    md.append('| 颗 | 按换入数 L 分窗 | 可替换窗的出槽数 n | 依据 |')
    md.append('|---|---|---|---|')
    for s in SEEDS:
        t, l = tag_count('COUNT %s L ' % s)
        m = re.match(r"COUNT \d+ L \{'L=0': (\d+), 'L=1': (\d+), 'L>=2': (\d+)\} n_in_replaceable \{(\d+): (\d+)\}",
                     l)
        md.append('| %s | L=0：%s，L=1：%s，L≥2：%s | 全部 %s 个窗 n=%s | %s |' % (
            s, g(int(m.group(1))), g(int(m.group(2))), g(int(m.group(3))), g(int(m.group(5))), m.group(4), t))
    md.append('')

# ---------------------------------------------------------------- 2 identity
md.append('### 2. 第 1 条：三种“相同”（逐位）\n')
md.append('| 颗 | 种类 | 动作数 | 占替换动作 | 含它的窗 | 占可替换窗 | 依据 |')
md.append('|---|---|---|---|---|---|---|')
names = (('eq_s0', 'Top-1 与 S0 相同'), ('eq_d', 'Top-1 与同出槽只删不换相同'),
         ('full_s0', '整份存储输出与 S0 相同'), ('full_d', '整份存储输出与同出槽只删不换相同'))
for s in SEEDS:
    for k, lab in names:
        d = seed(s)['identical'][k]
        v = [d['actions'], d['share_of_replacements'], d['windows'], d['share_of_replaceable_windows']]
        t = tag_flat('%s::identical/%s' % (s, k), v)
        md.append('| %s | %s | %s | %s | %s | %s | %s |' % (s, lab, g(v[0]), pct(v[1]), g(v[2]), pct(v[3]), t))
md.append('')

# ---------------------------------------------------------------- 3 effective
md.append('### 3. 第 2 条：有效候选数\n')
md.append('每窗有效候选数 ÷ 名义候选数（n×L）的分布：\n')
md.append('| 颗 | ' + ' | '.join(QN) + ' | 依据 |')
md.append('|---|' + '---|' * len(QN) + '---|')
for s in SEEDS:
    q = seed(s)['effective']['ratio_quantiles']
    t = tag_flat('%s::effective/ratio_quantiles' % s, q)
    md.append('| %s | ' % s + ' | '.join(g(x) for x in q) + ' | %s |' % t)
md.append('')
md.append('每个出槽下 L 个候选给出的互不相同轨迹数 ÷ L 的分布（所有可替换窗的所有出槽合在一起）：\n')
md.append('| 颗 | ' + ' | '.join(QN) + ' | 依据 |')
md.append('|---|' + '---|' * len(QN) + '---|')
for s in SEEDS:
    q = seed(s)['effective']['per_slot_distinct_share_quantiles']
    t = tag_flat('%s::effective/per_slot_distinct_share_quantiles' % s, q)
    md.append('| %s | ' % s + ' | '.join(g(x) for x in q) + ' | %s |' % t)
md.append('')
md.append('| 颗 | 有效候选数 ≤ 出槽数的窗 | 占可替换窗 | 这些窗按 L 分 | 依据 |')
md.append('|---|---|---|---|---|')
for s in SEEDS:
    e = seed(s)['effective']
    t1 = tag_flat('%s::effective/le_slots' % s, [e['windows_effective_le_slots'], e['share_effective_le_slots']])
    if MODE == 'claims':
        t2, l = tag_count('COUNT %s L ' % s)
        byL = re.search(r"eff_le_slots_by_L \{([^}]*)\}", l).group(1).replace("'", '')
    else:
        t2, byL = '', '—'
    md.append('| %s | %s | %s | %s | %s%s |' % (s, g(e['windows_effective_le_slots']),
                                              pct(e['share_effective_le_slots']), byL, t1, t2))
md.append('')

# ---------------------------------------------------------------- 4 invisible
md.append('### 4. 第 3 条：看不出的换入对象\n')
md.append('| 颗 | 换入对象（可替换窗的 L 之和） | 看不出的 | 占比 | 含看不出对象的窗 | 每窗占比的分位（最小…最大） | 依据 |')
md.append('|---|---|---|---|---|---|---|')
for s in SEEDS:
    d = seed(s)['invisible']
    v = [d['incoming_objects'], d['invisible'], d['share'], d['windows_with_any'], d['per_window_share_quantiles']]
    t = tag_flat('%s::invisible' % s, v)
    md.append('| %s | %s | %s | %s | %s | %s | %s |' % (s, g(v[0]), g(v[1]), pct(v[2]), g(v[3]),
                                                       ', '.join(g(x) for x in v[4]), t))
md.append('')

# ---------------------------------------------------------------- 5 displacement
md.append('### 5. 第 4 条：输出位移（毫米，Top-1 对 S0 的 Top-1，30 帧平均欧氏距离 ×1000）\n')
md.append('| 颗 | 动作 | 动作数 | ' + ' | '.join(QN) + ' | 依据 |')
md.append('|---|---|---|' + '---|' * len(QN) + '---|')
for s in SEEDS:
    for k, lab in (('deletion', '删除'), ('replacement', '替换')):
        d = seed(s)['displacement'][k]
        t = tag_flat('%s::displacement/%s/quantiles' % (s, k), [d['actions'], d['quantiles']])
        md.append('| %s | %s | %s | ' % (s, lab, g(d['actions'])) + ' | '.join(g(x) for x in d['quantiles']) +
                  ' | %s |' % t)
md.append('')
md.append('| 颗 | 动作 | =0 | <1 | <10 | <100 | <1000 | 依据 |')
md.append('|---|---|---|---|---|---|---|---|')
for s in SEEDS:
    for k, lab in (('deletion', '删除'), ('replacement', '替换')):
        sh = seed(s)['displacement'][k]['shares']
        v = [sh['=0'], sh['<1'], sh['<10'], sh['<100'], sh['<1000']]
        t = tag_flat('%s::displacement/%s/shares' % (s, k), v)
        md.append('| %s | %s | %s | %s |' % (s, lab, ' | '.join(pct(x) for x in v), t))
md.append('')

# ---------------------------------------------------------------- 6 window max
md.append('### 6. 第 5 条：每窗最大位移（毫米）\n')
md.append('“替换”一行在全部窗上只有可替换窗有值，所以两种范围的数相同。\n')
md.append('| 颗 | 取最大的对象 | 范围 | 窗 | 均值 | ' + ' | '.join(QN) + ' | 依据 |')
md.append('|---|---|---|---|---|' + '---|' * len(QN) + '---|')
for s in SEEDS:
    for k, lab in (('max_d', '删除'), ('max_r', '替换'), ('max_all', '两者合起来')):
        for sc, sl in (('all_windows', '全部窗'), ('replaceable_windows', '可替换窗')):
            d = seed(s)['window_max_displacement']['%s|%s' % (k, sc)]
            t = tag_flat('%s::window_max/%s/%s' % (s, k, sc), [d['windows'], d['mean'], d['quantiles']])
            md.append('| %s | %s | %s | %s | %s | ' % (s, lab, sl, g(d['windows']), g(d['mean'])) +
                      ' | '.join(g(x) for x in d['quantiles']) + ' | %s |' % t)
md.append('')

# ---------------------------------------------------------------- 7 cross
md.append('### 7. 三颗之间\n')
c = S['cross']
md.append('| 比较 | 三颗都相同的窗 | 有一颗不同的窗 | 另记 | 依据 |')
md.append('|---|---|---|---|---|')
p = c['partition']
t = tag_flat('cross::partition', [p['windows_same_in_all_seeds'], p['windows_differ_in_some_seed']])
md.append('| 相同输出的分组（S0、删除、替换一起分组） | %s | %s | | %s |' % (
    g(p['windows_same_in_all_seeds']), g(p['windows_differ_in_some_seed']), t))
d = c['dup_sig']
t = tag_flat('cross::dup_sig', [d['windows_same_in_all_seeds'], d['windows_differ_in_some_seed'],
                                d['windows_with_groups_in_some_seed'], d['of_which_same_in_all_seeds']])
md.append('| 替换之间的重复组（与 S0 相同的不算） | %s | %s | 至少一颗有重复组的窗 %s 个，其中三颗的组完全一样的 %s 个 | %s |' % (
    g(d['windows_same_in_all_seeds']), g(d['windows_differ_in_some_seed']), g(d['windows_with_groups_in_some_seed']),
    g(d['of_which_same_in_all_seeds']), t))
md.append('')
md.append('每窗最大位移（两者合起来）在两两种子之间的 Spearman 秩相关：\n')
md.append('| 范围 | 两颗 | 窗 | Spearman | 依据 |')
md.append('|---|---|---|---|---|')
for k in sorted(c['window_max_displacement_rank_correlation']):
    r = c['window_max_displacement_rank_correlation'][k]
    sc, pair = k.split('|')
    t = tag_flat('cross::spearman/%s/%s' % (sc, pair), [r['windows'], r['spearman']])
    md.append('| %s | %s | %s | %s | %s |' % ('全部窗' if sc == 'all_windows' else '可替换窗', pair, g(r['windows']),
                                             '%.4f' % r['spearman'], t))
md.append('')

# ---------------------------------------------------------------- 8 extra structural counts
if MODE == 'claims':
    md.append('### 8. 另核的结构计数（逐窗表在 241 上，只出个数）\n')
    md.append('| 颗 | 有“与同出槽只删不换相同”的窗 | 有重复组的窗 | 两样都有 | 只有重复组 | 只有前者 | 依据 |')
    md.append('|---|---|---|---|---|---|---|')
    for s in SEEDS:
        t, l = tag_count('COUNT %s windows ' % s)
        m = re.match(r'COUNT \d+ windows dup (\d+) eq_d (\d+) both (\d+) dup_only (\d+) eq_d_only (\d+)', l)
        md.append('| %s | %s | %s | %s | %s | %s | %s |' % (s, m.group(2), m.group(1), m.group(3), m.group(4),
                                                           m.group(5), t))
    t, l = tag_count('UNION ')
    m = re.match(r'UNION dup (\d+) eq_d (\d+) both (\d+) dup in all three (\d+) eq_d in all three (\d+)', l)
    md.append('| 三颗合并 | %s | %s | %s | | | %s |' % (m.group(2), m.group(1), m.group(3), t))
    md.append('')
    md.append('三颗都有重复组的窗 %s 个；三颗都有“与只删不换相同”的窗 %s 个 %s。' % (m.group(4), m.group(5), t))
    md.append('')

# ---------------------------------------------------------------- write
if MODE == 'claims':
    OUT.mkdir(exist_ok=True)
    names = ('FLAT_%s_20261225.txt' % TAG, 'TABLES_%s_20261225.md' % TAG, 'CLAIMS_TABLES_%s_20261225.txt' % TAG)
    for name, body in zip(names, ('\n'.join(flat) + '\n', '\n'.join(md) + '\n', '\n'.join(claims) + '\n')):
        with open(OUT / name, 'xb') as f:
            f.write(body.encode('utf-8'))
    back = (OUT / names[0]).read_text(encoding='utf-8').splitlines()
    assert back == flat
    for line in back:
        key, val = line.split(' = ', 1)
        json.loads(val)
    print('FLAT lines', len(flat), sha((OUT / names[0]).read_bytes()))
    print('TABLES', sha((OUT / names[1]).read_bytes()))
    print('CLAIMS', len(claims), 'next', cid, sha((OUT / names[2]).read_bytes()))
else:
    # owner-only: a new folder, protected before the file is written; nothing of the values is printed
    if Path.cwd() != T5:
        raise SystemExit('HOLD run from T5')
    acl_path = T5 / 'cl1330_keyan10/t1/exit_custody/owner_only.py'
    if sha(acl_path.read_bytes()) != '25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064':
        raise SystemExit('HOLD acl digest')
    spec = importlib.util.spec_from_file_location('render_acl', acl_path)
    acl = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(acl)
    acl.identity()
    if OUT.exists():
        raise SystemExit('HOLD out exists')
    acl.protect(OUT, fresh=True)
    name = 'TABLES_%s_20261225.md' % TAG
    body = ('\n'.join(md) + '\n').encode('utf-8')
    with open(OUT / name, 'xb') as f:
        f.write(body)
    acl.private(OUT / name, False)
    acl.private(OUT, True)
    if (OUT / name).read_bytes() != body:
        raise SystemExit('HOLD readback')
    print('OWNER_ONLY', name, len(body), sha(body))
