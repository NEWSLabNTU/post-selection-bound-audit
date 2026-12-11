"""Summarise STANDIN_EVIDENCE.json (synthetic stand-in only) into markdown for REPORT_CL436.

usage: python make_evidence_md.py <STANDIN_EVIDENCE.json> <out.md>
Prints no synthetic score values: per class the number of checks and passes, check families with their multiplicity,
counts, boundary counters, and per cohort the stop category / seed states / reading categories.
"""
import json
import re
import sys
from collections import OrderedDict

ORDER = ('Receipts/Scalar', 'Noise', 'Fit/Annotations', 'Pair', 'Draws', 'Placebo/Profile', 'Arms', 'Census/Forecasts',
         'Step 1a', 'Literals')


def family(k):
    k = re.sub(r'_(2026100[678])(_2026100[678])?(_(23|32|st|ts))?$', '', k)
    k = re.sub(r'_(2026100[678])_(N1b?\|[0-9.]+|N1b?_[0-9.]+|[0-9.]+)$', '', k)
    k = re.sub(r'_2026100[678]_', '_*_', k)
    k = re.sub(r'_(0\.01|0\.1)$', '', k)
    return k


def main(src, out):
    ev = json.load(open(src, encoding='utf-8'))
    L = []
    tot = ok = 0
    L.append('| 类 | 检查数 | 通过 | 检查族（括号内为该族条目数） | 附带计数 |')
    L.append('|---|---|---|---|---|')
    for cls in ORDER:
        c = ev['classes'].get(cls)
        if c is None:
            L.append('| %s | 0 | — | 缺 | |' % cls)
            continue
        chk = c['checks']
        n, p = len(chk), sum(1 for v in chk.values() if v is True)
        tot += n
        ok += p
        fam = OrderedDict()
        for k in chk:
            f = family(k)
            fam[f] = fam.get(f, 0) + 1
        fams = '; '.join('%s (%d)' % (f, m) if m > 1 else f for f, m in fam.items())
        cnt = c.get('counts') or {}
        L.append('| %s | %d | %d | %s | %s |' % (cls, n, p, fams.replace('|', '/'),
                                                 ', '.join('%s=%s' % kv for kv in cnt.items())))
    L.append('')
    L.append('合计 %d 项检查，%d 项通过。' % (tot, ok))
    failed = [(c, k) for c, v in ev['classes'].items() for k, x in v['checks'].items() if x is not True]
    L.append('未通过：%s' % ('无' if not failed else ', '.join('%s:%s' % f for f in failed)))
    L.append('')
    b = ev['boundary']
    L.append('边界证据：')
    for case in ('absent', 'mismatched'):
        v = b.get(case)
        L.append('- 放行文件%s：%s；计数器 %s' % ({'absent': '缺失', 'mismatched': '摘要不符'}[case],
                                          'refused' if isinstance(v, dict) and v.get('refused') else repr(v),
                                          json.dumps((v or {}).get('counters') if isinstance(v, dict) else None,
                                                     sort_keys=True)))
    er = b.get('entry_real_without_release') or {}
    L.append('- 生产入口以 `--mode real` 且不给放行文件启动：rc %s，停止记录 %s' % (
        er.get('rc'), json.dumps(b.get('entry_real_stop'), ensure_ascii=False, sort_keys=True)))
    for s, v in (b.get('seed_status_counters') or {}).items():
        L.append('- 基础队列种子 %s 进程结束时的计数器：%s' % (s, json.dumps(v, sort_keys=True)))
    L.append('')
    L.append('| 队列 | 种子状态 | 停止（类别 / 阶段） | 联合判读类别 |')
    L.append('|---|---|---|---|')
    for name, c in ev['cohorts'].items():
        if name == 'base':
            st = {s: (r or {}).get('rc') for s, r in (c.get('seeds') or {}).items()}
            L.append('| base | rc %s；joint rc %s | — | 见各类检查 |' % (json.dumps(st), (c.get('joint') or {}).get('rc')))
            continue
        stop = c.get('stop') or {}
        rd = c.get('readings') or {}
        cats = ''
        if rd:
            cats = 'passing %s; m_mm ref %s; endpoints %s; search %s; retest %s' % (
                rd['census'].get('passing'), rd['thresholds'].get('m_mm_reference_seed'),
                json.dumps(rd.get('endpoints'), ensure_ascii=False), rd.get('search'), rd.get('retest'))
        L.append('| %s | %s | %s | %s |' % (name, json.dumps(c.get('statuses')), '%s / %s' % (stop.get('category'),
                                                                                               stop.get('stage'))
                                           if stop else '—', cats.replace('|', '/')))
    open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
    print('checks', tot, 'pass', ok, 'failed', len(failed))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
