"""Assemble REPORT_CL436.md from the hand-written head/sections and the generated tables.

usage: python assemble_report.py <head.md> <static.md> <open.md> <rowtable.md> <evidence.md> <touch.json> <listing.txt> <out.md>
listing.txt: lines '<relative path> <bytes>' of the base cohort run directory (synthetic).
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'code'))
from womdr import writers as W  # noqa: E402  (allowlist only; no data)

CLASS_CN = {'K': 'K 键', 'L': 'L 访问后标量', 'J': 'J 逐窗／逐动作 ADE 与增益', 'G': 'G 登记聚合', 'D': 'D 逐抽样分量'}


def files_table(listing):
    groups = {}
    for line in open(listing, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        p, size = line.rsplit(' ', 1)
        pat = [(rx, c) for rx, c in W.ALLOW if re.fullmatch(rx, p)]
        key = re.sub(r'2026100[678]', '<seed>', p)
        key = re.sub(r'pair/[^/]+/', 'pair/<roles>/', key)
        cls = pat[0][1] if pat else 'NOT ALLOWLISTED'
        g = groups.setdefault(key, {'n': 0, 'cls': cls, 'bytes': 0})
        g['n'] += 1
        g['bytes'] += int(size)
    L = ['| 文件（相对运行根） | 个数 | 允许的类别 | 合成队列中的总字节 |', '|---|---|---|---|']
    for k in sorted(groups):
        g = groups[k]
        L.append('| `%s` | %d | %s | %d |' % (k, g['n'], ' + '.join(CLASS_CN.get(c, c) for c in g['cls'])
                                            if g['cls'] != 'NOT ALLOWLISTED' else '**不在清单**', g['bytes']))
    bad = [k for k, g in groups.items() if g['cls'] == 'NOT ALLOWLISTED']
    return '\n'.join(L) + '\n', bad


def touch_table(path):
    rows = json.load(open(path, encoding='utf-8'))
    L = ['| 冻结文件（文件 SHA，未改） | 冻结函数（段 SHA，行） | 读取器函数（段 SHA，行） | 改动 | 规格依据 |', '|---|---|---|---|---|']
    for r in rows:
        L.append('| `%s` `%s…` | `%s` `%s…` (%d–%d) | `%s:%s` `%s…` (%d–%d) | %s | %s |' % (
            r['frozen_file'].split('/')[-1], r['frozen_file_sha256'][:8], r['frozen_function'],
            r['frozen_function_sha256'][:8], r['frozen_lines'][0], r['frozen_lines'][1], r['womdr_file'],
            r['womdr_function'], r['womdr_function_sha256'][:8], r['womdr_lines'][0], r['womdr_lines'][1], r['change'],
            r['spec']))
    return '\n'.join(L) + '\n'


def main(head, static, opn, rowtable, evidence, touch, listing, out):
    ft, bad = files_table(listing)
    s = open(head, encoding='utf-8').read()
    s = s.replace('{{ROWTABLE}}', open(rowtable, encoding='utf-8').read())
    s = s.replace('{{EVIDENCE}}', open(evidence, encoding='utf-8').read())
    st = open(static, encoding='utf-8').read()
    st = st.replace('{{TOUCH_TABLE}}', touch_table(touch)).replace('{{FILES_TABLE}}', ft)
    cut = st.index('## 5.')
    s = s.replace('{{STATIC_3}}', st[:cut].rstrip() + '\n').replace('{{STATIC_REST}}', st[cut:].rstrip() + '\n')
    s = s.replace('{{OPEN}}', open(opn, encoding='utf-8').read())
    left = re.findall(r'\{\{[A-Z_0-9]+\}\}', s)
    open(out, 'w', encoding='utf-8', newline='\n').write(s)
    print('unfilled placeholders:', left, '| not allowlisted:', bad)


if __name__ == '__main__':
    main(*sys.argv[1:9])
