"""Build the CL1081 delivery from template.md and HOST_DIFF_01.txt: tables and claims come from the output file.
Usage: <python> -B make_delivery.py <out .md (new)>"""
import hashlib, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; O = r'host_measure_cl1081\HOST_DIFF_01.txt'
txt = (H / 'HOST_DIFF_01.txt').read_text(encoding='utf-8'); L = txt.splitlines()
P = lambda rel: CP / rel.replace('\\', '/')
def out(tag, rel, rx, n):
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {B}{rel} | regex {rx} | exactly {n}'
sha = lambda tag, rel: f'{tag} | sha | {B}{rel} | {hashlib.sha256(P(rel).read_bytes()).hexdigest()}'
def ln(tag, start):
    """claim that the whole output line beginning with start is as it stands now (quotes become .)"""
    hit = [x for x in L if x.startswith(start)]; assert len(hit) == 1, (tag, start, len(hit))
    return out(tag, O, '^' + re.escape(hit[0]).replace('"', '.').replace('\\ ', ' ').replace('\\-', '-') + '$', 1)
c = [f'C01 | sha | T5\\cl1081_dense_n1_baseline_reading_and_host_measure\\DISPATCH_CL1081_DENSE_N1_BASELINE_AND_HOST_MEASURE.md | 2703490e8d49f9168caee4067032b213bbca30bd3c5bc9a05b6ff034dac8f348',
     ln('C02', 'ITEM1_COUNT fh95_06 ALL '), ln('C03', 'ITEM2 fh95_06 R '), ln('C04', 'ITEM4 fh95_06 R '), ln('C05', 'PAIR fh95_06 '), ln('C06', 'PAIR s0_06 '), ln('C07', 'PAIR s0_07 '), ln('C08', 'PAIR s0_08 '),
     ln('C09', 'ITEM3 s0_06 '), ln('C10', 'ITEM3 s0_07 '), ln('C11', 'ITEM3 s0_08 '), ln('C12', 'ITEM1_COUNT fh95_06 R '), ln('C13', 'ITEM1_COUNT fh95_06 D '), ln('C14', 'ITEM1_COUNT fh95_06 O '), ln('C15', 'ITEM1_COUNT fh95_06 S0 '),
     ln('C16', 'ITEM1_COUNT s0_06 ALL '), ln('C17', 'ITEM1_COUNT s0_07 ALL '), ln('C18', 'ITEM1_COUNT s0_08 ALL '), out('C19', r'host_measure_cl1081\HOST_DIFF_01_over.csv', r'^(?:fh95_06,|s0_0[678],)'.replace('|', '') if False else r'^\w+_0[678],\w+,', 123), sha('C20', O),
     ln('C21', 'ITEM3 fh95_06 '), ln('C22', 'EXTRA fh95_06 '), ln('C23', 'ITEM3_WINDOW fh95_06 956403380d72df50 '),
     sha('C24', r'host_measure_cl1081\measure_host_diff.py'), sha('C25', r'host_measure_cl1081\ACCEPTANCE_PLAN_CL1081.md'), sha('C26', r'host_measure_cl1081\PLAN_DIGESTS_CL1081_01.txt'),
     out('C27', O, r'^CONTROL \w+ \S+ counted as required$', 12), out('C28', O, r'^RESULT PASS keys, row counts and controls$', 1),
     out('C29', r'n0_entry\records\noise_ready118_02.txt', r'^KIND [DR] rows \d+ over_1e-3_m (?:67)?8? top_flips 0 ', 2), out('C30', r'dense_x118\records\cl1081_pull118_main0.txt', r'^RESULT OK$', 1),
     'N01 | nocode | 本会话这次的动作：从 118 拉回一份已存的行，其余在本机读已存文件', 'N02 | nocode | 由测量结果推出的判断或限定，依据写在同一条里']
f = lambda v: f'{v:.3g}' if v >= 1e-3 else f'{v:.2e}'
def table(item, what, first):
    rows, n = [], first
    for pair, kinds, label in (('fh95_06', ('R', 'D', 'O', 'S0'), '95 窗 '), ('s0_06', ('S0',), '06 全窗 '), ('s0_07', ('S0',), '07 全窗 '), ('s0_08', ('S0',), '08 全窗 ')):
        for k in kinds:
            s = f'{item} {pair} {k} {what} '; d = json.loads([x for x in L if x.startswith(s)][0][len(s):]); tag = f'C{n}'; n += 1; c.append(ln(tag, s))
            rows.append(f'| {label}{k}（{d["rows"]:,}）[{tag}] | ' + ' | '.join(f(d['quantiles_m'][q]) for q in ('0.5', '0.9', '0.99', '0.999', '1.0')) + ' | ' + ' | '.join(str(d['over'][t]) for t in ('0.001', '0.01', '0.1', '1')) + ' |')
    return '\n'.join(rows)
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body
t2, t4 = table('ITEM2', 'first_choice_max_abs', 40), table('ITEM4', 'first_choice_mean_displacement', 50)
w = re.findall(r'^ITEM3_WINDOW fh95_06 (\S+) rows_over (\d+) of (\d+) kinds (\{.*?\}) max_mean_disp_m (\S+)$', txt, re.M); assert len(w) == 7
c.append(out('C60', O, r'^ITEM3_WINDOW fh95_06 ', 7)); assert sum(int(x[1]) for x in w) == 18
t3 = '\n'.join(f'| `{a}` [C60] | {b} | {n} | {"、".join(json.loads(k))} | {float(v):.4f} |' for a, b, n, k, v in w)
for key, val in (('@@ITEM2@@', t2), ('@@ITEM3@@', t3), ('@@ITEM4@@', t4)):
    assert body.count(key) == 1; body = body.replace(key, val)
body += ('## 9. 文件\n\n- 输出 `HOST_DIFF_01.txt`、逐行清单 `HOST_DIFF_01_over.csv`、脚本 `measure_host_diff.py`，都在 `host_measure_cl1081\\` 下 [C20][C24]。\n\n```access\nREAD   | pc  | ' + B[:-1] + '\nWRITE  | pc  | ' + B + '*\n'
         'READ   | pc  | T5\\cl1081_dense_n1_baseline_reading_and_host_measure\nREAD   | 118 | /home/thsxw/dense_x118_20261211\n```\n\n```claims\n' + '\n'.join(sorted(c)) + '\n```\n')
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body))
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags))
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
