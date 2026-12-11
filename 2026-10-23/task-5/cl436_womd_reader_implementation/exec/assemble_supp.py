"""Assemble REPORT_CL436_SUPPLEMENT_01.md.

usage: python assemble_supp.py <scratch_dir> <evidence.json> <evidence.md> <listing.txt> <tar_sha> <out.md>
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble_report import files_table  # noqa: E402


def supp_details(ev):
    L = ['', '补充 01 的专项证据：', '']
    rv = ev.get('release_variants') or {}
    if rv:
        L.append('- 放行拒绝的五种变体（替身模式，同一验证函数）：' + '；'.join('%s → %s' % kv for kv in rv.items()))
    rg = (ev.get('cohorts') or {}).get('release_granted') or {}
    if rg:
        res = rg.get('result') or {}
        L.append('- 齐备放行队列：三颗种子 rc %s，联合 rc %s，停止记录 %s' % (
            json.dumps({s: (r or {}).get('rc') for s, r in (res.get('seeds') or {}).items()}),
            (res.get('joint') or {}).get('rc'), rg.get('stop')))
    rr = ev.get('real_receipts') or {}
    if rr:
        L.append('- 241 上真实收据的解析（生产函数）：CL250 控件 %s；CL308 噪声门 %s；人口收据 %s' % (
            json.dumps(rr.get('cl250'), ensure_ascii=False), json.dumps(rr.get('cl308'), ensure_ascii=False),
            json.dumps(rr.get('population'), ensure_ascii=False)))
    nc = ((ev.get('classes') or {}).get('Noise') or {}).get('counts') or {}
    early = {k: v for k, v in nc.items() if k.startswith('early_')}
    if early:
        L.append('- 早期数组检查覆盖：' + '，'.join('%s %s' % kv for kv in early.items()))
    lg = (ev.get('cohorts') or {}).get('item11_large') or {}
    if lg:
        L.append('- 加大队列 `item11_large`：种子状态 %s，停止记录 %s' % (json.dumps(lg.get('statuses')), lg.get('stop')))
    L.append('- 补充步骤的异常：%s' % ('无' if not ev.get('errors') else json.dumps(list(ev['errors']), ensure_ascii=False)))
    return '\n'.join(L) + '\n'


def main(scr, evp, evmd, listing, tarsha, out):
    ev = json.load(open(evp, encoding='utf-8'))
    n = sum(len(c['checks']) for c in ev['classes'].values())
    head = open(os.path.join(scr, 'supp_head.md'), encoding='utf-8').read().replace('{{NCHECKS}}', str(n)) \
        .replace('{{TARSHA}}', tarsha)
    body = open(os.path.join(scr, 'supp_body.md'), encoding='utf-8').read()
    tail = open(os.path.join(scr, 'supp_tail.md'), encoding='utf-8').read() \
        .replace('{{DIFF}}', open(os.path.join(os.path.dirname(evp), 'DIFF_dev10_dev15.md'), encoding='utf-8').read())
    sec3 = '## 3. 全入口替身干跑（run 15）\n\n' + open(evmd, encoding='utf-8').read() + supp_details(ev)
    ft, bad = files_table(listing)
    sec3 += '\n基础队列写出的文件（全部在封闭清单内%s）：\n\n' % ('' if not bad else '；**不在清单：%s**' % bad) + ft
    rows = open(os.path.join(os.path.dirname(evp), 'ROWTABLE_CL436.md'), encoding='utf-8').read()
    sec4 = ('## 4. 逐量表 271 行（更新）\n\n状态码同原回报：D = 同一次替身调用里的独立逐值比较通过；B = 分支、单元、字面量'
            '或纯算术检查通过；X = 只执行、无独立比较（本次为 0 行）。\n\n' + rows)
    txt = head + body + sec3 + '\n' + sec4 + '\n' + tail
    open(out, 'w', encoding='utf-8', newline='\n').write(txt)
    import re
    print('checks', n, 'unfilled', re.findall(r'\{\{[A-Z_0-9]+\}\}', txt), 'not allowlisted', bad)


if __name__ == '__main__':
    main(*sys.argv[1:7])
