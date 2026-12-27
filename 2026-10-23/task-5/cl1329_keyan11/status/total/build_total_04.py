# -*- coding: utf-8 -*-
"""v4, 2026-12-21: copy of build_total_03.py plus one checked replacement in section 6.2 (the near-tie sentence now names the 10 rows and their ledger score gaps, as 6.3 and appendix 5 do).
PC, research 11. Builds the ONE total report from a template, a values file and the fragments of my earlier files.
Tags [@key] become [Cnn]; the claims block is written from the files on disk, and a claim copied from an earlier report keeps that report's digest.
usage: python -I -B build_total_03.py <T5> <template> <values> <out, new>
v3 (12-21): a values block "=== KEYS" adds source keys, one "key = T5-relative path" per line."""
import hashlib, re, sys
from pathlib import Path

T5, tpl, val, out = (Path(x) for x in sys.argv[1:5]); K = T5 / 'cl1329_keyan11'; BS = chr(92)
L = 'cl131_post_seed2_tools/phase_b/ssh_log/'
REP = {'d': 'status/DRAFT_ROUND_20261220_03.md', 'w': 'REPLY_SUPP_W2_KEYAN11_20261218_r3.md', 'x': 'REPORT_DA_TOFF_KEYAN11_20261218_r2.md', 'tm': 'REPORT_TIMING_SUCCESSION_KEYAN11_20261219.md',
       'e': 'REPORT_E_REVIEW_SUCCESSION_KEYAN11_20261219.md', 's1': 'REPORT_SUPP01_K6_ENTRY_CORE_DIGEST_KEYAN11_20261219.md', 's2': 'REPORT_SUPP02_K6_TREE_A_OPTION_B_KEYAN11_20261219.md',
       's3': 'REPORT_SUPP03_K6_107_MTR_SEAM_KEYAN11_20261219.md', 't': 'TABLES243_SECTION_KEYAN11_20261220.md'}
FILES = {'takeover': 'cl1329_keyan11/TAKEOVER_KEYAN11_20261218.md', 'a02': 'cl1329_keyan11/status/A02_CLOSE_02.txt', 'toff': 'cl1329_keyan11/arm_toff/TOFF_READ_01.txt',
         'ten': 'cl1329_keyan11/ndp243/tables2/result_ten/s3/compare.json', 'tenlog': 'cl1329_keyan11/ndp243/tables2/result_ten/s3.log', 'optb': 'cl1329_keyan11/k6sim/OPTION_B_01.txt',
         'gatecheck': 'cl1329_keyan11/newnum/CORE_GATE_CHECK_01.txt', 'budcde': 'cl1329_keyan11/k6sim/BUDGET_CDE_01.txt', 'bude2': 'cl1329_keyan11/newnum/BUDGET_E2_01.txt',
         'special': 'cl1329_keyan11/k6sim/records/special_118_01.out', 'dir': 'cl_mainline_next_keyan11_k6_20261219/NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md',
         'e2all': 'cl1329_keyan11/k6sim/records/wait_e2all_118_01.out', 'collect': 'cl1329_keyan11/da29/r2/collect_01/COLLECT_CHECKS.txt', 'r1404': 'cl1329_keyan11/OWNER_RULING_20261219_1404.txt',
         'supp2': 'cl_mainline_supp_243_tables2_20261220/SUPP_KEYAN11_243_NDPNET_TABLES2_20261220.md', 'dec': L + '10074_10.4.42.241/stdout.txt', 'ready': L + '10055_10.4.42.241/stdout.txt',
         'launch': 'cl1329_keyan11/newnum/a03/LAUNCH_a03_01.log.txt', 'r3': 'cl1329_keyan11/REPORT_NEXT_KEYAN11_20261218_r2.md', 'round': 'cl1329_keyan11/REPORT_ROUND_K6_A03_MERGED_KEYAN11_20261219.md',
         'tabs': 'cl1329_keyan11/TABLES243_SECTION_KEYAN11_20261220.md', 'gpu0': 'cl1329_keyan11/status/STATUS_241_GPU0_FREE_KEYAN11_20261219_1123.md', 'lc': 'cl1329_keyan11/status/STATUS_LOCAL_CHECK_KEYAN11_20261219_0507.md'}
FILES.update({k: 'cl1329_keyan11/' + v for k, v in REP.items() if k not in ('d', 't')}); FILES['xda'] = FILES['x']
src, claims = {}, {}
for k, v in REP.items():
    s = (K / v).read_text('utf-8'); head, block = s.split('```claims\n'); src[k] = head.splitlines()
    claims[k] = {x.split(' | ', 1)[0].strip(): x.split(' | ', 1)[1].strip() for x in block.split('```')[0].splitlines() if x.strip()}
def tag(k, text): return re.sub(r'\[(C\d\d)\]', rf'[@{k}.\1]', text)
def inner(line):  # a tag behind the last bar of a table row goes into the last cell
    m = re.match(r'^(\|.*)\|\s*((?:\[@?[\w.]+\])+)\s*$', line); return f'{m[1].rstrip()} {m[2]} |' if m else line
def section(k, heading):
    a = src[k]; i = a.index(heading); lv = len(heading) - len(heading.lstrip('#')); j = i + 1
    while j < len(a) and not re.match(r'^#{1,%d} ' % lv, a[j]): j += 1
    return [inner(tag(k, x)) for x in a[i + 1:j]]
def trim(a):
    a = list(a)
    while a and not a[0].strip(): a.pop(0)
    while a and not a[-1].strip(): a.pop()
    return a
def table(k, header, t=None):
    a = src[k]; hit = [i for i, x in enumerate(a) if x.startswith(header)]; assert len(hit) == 1, (header, hit); i = j = hit[0]
    while j < len(a) and a[j].startswith('|'): j += 1
    rows = [inner(tag(k, x)) for x in a[i:j]]
    return rows[:2] + [r if '[@' in r or not t else r.rstrip()[:-1].rstrip() + f' {t} |' for r in rows[2:]]
def one(k, start):
    hit = [x for x in src[k] if x.startswith(start)]; assert len(hit) == 1, (start, len(hit)); return tag(k, hit[0])
def sub(text, pairs):
    for a, b in pairs: assert text.count(a) == 1, (text.count(a), a); text = text.replace(a, b)
    return text
J = '\n'.join
def replay():
    a = section('d', '## 三、243 复放（NDPNet 零幅度，附加任务）'); keep = [x for x in a if x.startswith('- ')]
    first = next(x for x in a if x.startswith('**属于')); none = next(x for x in a if x.startswith('**没有查到的'))
    none = sub(none, [('；N2 06 其余不过门的窗、其他种子。并列的两条候选轨迹相隔多远，复放时没有查，后来在第四节补读到了。', '；其他种子有没有同样的散开。')])
    return J([first, ''] + keep + ['', none])
def stages():
    return sub(J(trim(section('d', '### 发号前的分段对照'))), [('**先更正上一件两处错误。**', '**先更正 12 月 19 日 14:43 那件的两处错误。**'), ('二，上一件说', '二，那件说')])
HA = '## 一、HP07-a05（AutoBot 多目标留出）'
def a05():
    a = section('d', HA); i = next(i for i, x in enumerate(a) if x.startswith('单位毫米，向上取到')); j = next(i for i, x in enumerate(a) if x.startswith('**不能怎么用'))
    return sub(J(trim(a[:i] + ['18 行明细在附录乙。', ''] + a[j:])), [('O 到 U 因此与 H 到 U 逐个相同，下表不重列。', 'O 到 U 因此与 H 到 U 逐个相同，不另列。')])
def a05_table():
    a = section('d', HA); t = [x for x in a if x.startswith('|')]; assert len(t) == 20; return J(t)
def replay_tables():
    a = section('d', '## 三、243 复放（NDPNet 零幅度，附加任务）'); i = next(i for i, x in enumerate(a) if x.startswith('| 遍 |')); j = next(i for i, x in enumerate(a) if x.startswith('- **第 18 片是并列'))
    return J(trim(a[i:j]))
def read5():
    return sub(J(trim(section('d', '### 顺带的读表'))), [('五项都读到了，没有“未查到”。', '五项都读到了。')])
def four():
    a = section('d', '## 四、243 四窗鉴别（NDPNet，严格确定性）'); i = next(i for i, x in enumerate(a) if x.startswith('对象是复放')); j = a.index('### 顺带的读表')
    return sub(J(trim(a[i:j])), [('（见读表第 5 项）', '（见附录戊第 5 项）'), ('前面复放里看到的散开', '6.1 里看到的散开')])
def bullets():
    a = [x for x in section('d', '## 五、243 四项读表（NDPNet，已单独交过）') if x.startswith('- ')]; assert len(a) == 6
    return J(a + ['', one('t', '距离都是前 30 帧')])
def full():
    a = src['t']; i = a.index('## 表一 正式账本的并列普查'); j = a.index('## 做法与核对')
    return J(trim([re.sub(r'^## ', '### ', inner(tag('t', x))) for x in a[i:j]]))
def ten():
    a = (K / 'ndp243/tables2/SECTION_TEN_01.txt').read_text('utf-8').splitlines(); o = []
    for x in a:
        if not x.strip() or x.startswith(('| 窗', '|---')): o.append(x)
        elif x.startswith('|'): o.append(x.rstrip()[:-1].rstrip() + ' [@ten] |')
        elif x.startswith('四遍，'): o.append(x + '[@tenlog]')
        elif x.startswith('- 首选不同的行'): o.append(x + '[@ten][@d.C39]')
        else: o.append(x + '[@ten]')
    return sub(J(trim(o)), [('**10 个窗都是甲：两条路径各自可重复，彼此逐字节相同。** 这 10 个窗', '这 10 个窗')])
def methods():
    r = section('d', '## 三、243 复放（NDPNet 零幅度，附加任务）'); m = trim(section('d', '### 只读核实与做法')); t = trim(section('t', '## 做法与核对'))
    p = [x for x in r if x.startswith(('**与原批不同的条件', '**检查与改动'))]; assert len(p) == 2
    return J(['### 复放', ''] + [x for q in p for x in (q, '')] + ['### 前 4 个窗的鉴别', ''] + m + ['', '### 读表', ''] + t)
def w2():
    o = ['列名沿用主线补充指令 W2 的定义。各量都是对全体场景的贡献。[@w.C01][@w.C12]', ''] + table('w', '| 模型与成员 | W2 | hS', '[@w.C12]') + [''] + table('w', '| 模型与成员 | S 独优 p', '[@w.C12]') + ['']
    o += [one('w', '第二张表各列是'), '', '出手窗内的净贡献：[@w.C13]', ''] + table('w', '| 格与成员 | W2 | D_A', '[@w.C13]')
    o += ['', '出手率与回退敏感性：[@w.C14]', ''] + table('w', '| 模型与成员 | 出手记录数', '[@w.C14]') + [''] + table('w', '| 合并值，r=25%', '[@w.C14]') + ['', one('w', '分母含全部出手记录')]
    return J(o)
OLD = [('takeover', '12-18 20:58，接班确认'), ('w', '12-18 21:01，W2 两格排序表与出手窗净贡献'), ('r3', '12-18 21:53，首轮执行回报'), ('x', '12-18 23:00，D_A 与 T_off'), ('tm', '12-19 01:18，精简 K6 计时'),
       ('e', '12-19 02:20，K6 判停、T_off 实收'), ('s1', '12-19 02:37，补充件 01'), ('lc', '12-19 05:07，本机核查'), ('s2', '12-19 05:29，补充件 02'), ('s3', '12-19 06:48，补充件 03'), ('gpu0', '12-19 11:23，GPU0 空闲通报'),
       ('round', '12-19 14:43，a03 合送'), ('tabs', '12-20 03:52，243 读表小节')]
def old(): return J(['| 件 | 文件 |', '|---|---|'] + [f"| {n} | `{FILES[k].split('/')[-1]}` [@{k}] |" for k, n in OLD])
MACRO = {'STAGES': stages, 'A05': a05, 'A05_TABLE': a05_table, 'REPLAY_BULLETS': replay, 'REPLAY_TABLES': replay_tables, 'DRAFT3_READ': read5, 'DRAFT3_FOUR': four, 'TABLES_BULLETS': bullets, 'TABLES_FULL': full, 'TEN': ten, 'METHODS': methods, 'W2_TABLES': w2,
         'MTR_TABLE': lambda: J(table('s3', '| 要核的 |')), 'SUPERSEDED': old}
text = []
for x in tpl.read_text('utf-8').splitlines():
    if x.startswith('@@DRAFT3 '): text += trim(section('d', x[9:]))
    elif x.startswith('@@'): text.append(MACRO[x[2:].strip()]())
    else: text.append(x)
text = J(text) + '\n'
V = {}
for part in re.split(r'^=== ', val.read_text('utf-8'), flags=re.M)[1:]:
    n, b = part.split('\n', 1); V[n.strip()] = b.strip()
for x in V.pop('KEYS', '').splitlines():  # v3: extra source keys from the values file, "key = T5-relative path"
    k, p = (y.strip() for y in x.split('=', 1)); assert k not in FILES and '.' not in k and (T5 / p).is_file(), (k, p); FILES[k] = p
for n, b in V.items(): assert '{{%s}}' % n in text, n; text = text.replace('{{%s}}' % n, b)
ids, lines = {}, []
def body(key):
    if '.' in key: k, c = key.split('.'); return claims[k][c]
    p = FILES[key] if key in FILES else key
    return f"sha | T5{BS}{p.replace('/', BS)} | {hashlib.sha256((T5 / p).read_bytes()).hexdigest()}"
def number(m):
    b = body(m[1])
    if b not in ids: ids[b] = f'C{len(ids) + 1:02d}'; lines.append(f'{ids[b]} | {b}')
    return f'[{ids[b]}]'
OLD62 = '所以首选翻动不能归到某一边算错，它来自几乎并列的分数。'  # v4
assert text.count(OLD62) == 1, text.count(OLD62)
text = text.replace(OLD62, '所以首选翻动不能归到某一边算错。原批与正式账本首选不同的那 10 行，在正式账本里两个分数并列或只差 1 到 2 个单位，见 6.3 和附录戊。')
text = re.sub(r'\[@([^\]]+)\]', number, text)
assert not re.search(r'\[@|@@', text), re.findall(r'.{0,30}(?:\[@|@@).{0,30}', text)[:5]
out.open('x', encoding='utf-8', newline='\n').write(text + '\n```claims\n' + J(lines) + '\n```\n')
print('WROTE', out, hashlib.sha256(out.read_bytes()).hexdigest(), 'lines', text.count('\n'), 'chars', len(text), 'claims', len(ids)); print('OPEN', sorted(set(re.findall(r'\{\{\w+\}\}', text))))
