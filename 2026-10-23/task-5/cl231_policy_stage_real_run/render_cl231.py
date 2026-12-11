"""CL231: render report_P7.json / report_P8.json / selection/*.json (R-own) and report_diag.json (two --diag-out)
into Markdown tables.  Mechanical rendering only: every leaf of the JSON is listed (bootstrap_index_sha256 omitted
from the tables; the JSON files are delivered with their SHA).  No new quantity is computed except the
'exceeds / does not exceed' wording for theta (strict >, stated in the report).
usage: python render_cl231.py OWN_DIR DIAG_ADD_DIR DIAG_LOSO_DIR DELTA OUT_MD
"""
import json
import math
import os
import sys

SYS = ('20261006', '20261007', '20261008')


def f(x):
    if x is None:
        return 'NA'
    if isinstance(x, bool):
        return str(x)
    if isinstance(x, float):
        if math.isnan(x):
            return 'NaN'
        return repr(x)
    if isinstance(x, str) and x in ('Infinity', '-Infinity', 'NaN'):
        return x
    return str(x)


def band_str(b):
    if b is None:
        return ''
    if not b.get('usable', False):
        return '不可用：' + '; '.join(b.get('reasons') or []) + (' (n_days %s)' % b.get('n_days') if 'n_days' in b else '')
    s = '[%s, %s]' % (f(b['low']), f(b['high']))
    s += ' se %s, q %s, n_days %s' % (f(b.get('se')), f(b.get('q')), f(b.get('n_days')))
    return s


def counts(d):
    ks = [k for k in ('n_windows', 'n_recordings', 'n_days', 'acted', 'windows', 'n_acted') if k in d]
    return ', '.join('%s %s' % (k, d[k]) for k in ks)


def item_rows(key, d, out):
    """Turn one item into (label, cell) rows; d may be scalar, list, or dict."""
    if not isinstance(d, dict):
        out.append((key, f(d) if not isinstance(d, list) else json.dumps(d, ensure_ascii=False)))
        return
    if 'value' in d:
        out.append((key, f(d['value'])))
        if 'band' in d:
            b = d['band']
            if b.get('usable') and 'estimate' in b and isinstance(d['value'], float) and abs(b['estimate'] - d['value']) > 1e-9 * max(1, abs(d['value'])):
                out.append((key + ' 带估计≠点值', f(b['estimate'])))
            out.append((key + ' 带', band_str(b)))
        c = counts(d)
        if c:
            out.append((key + ' 计数', c))
        for k, v in d.items():
            if k not in ('value', 'band', 'n_windows', 'n_recordings', 'n_days', 'acted', 'windows', 'n_acted', 'day_series'):
                item_rows(key + '.' + k, v, out)
        return
    for k, v in d.items():
        item_rows(key + '.' + str(k), v, out)


def table(cols, colnames, md):
    """cols: list of dicts key -> item (or None)."""
    per = []
    order = []
    for c in cols:
        rows = []
        if c is not None:
            for k in c:
                item_rows(k, c[k], rows)
        dd = {}
        for lab, cell in rows:
            dd[lab] = cell
            if lab not in order:
                order.append(lab)
        per.append(dd)
    md.append('| 项 | ' + ' | '.join(colnames) + ' |')
    md.append('|---' * (len(colnames) + 1) + '|')
    for lab in order:
        md.append('| ' + lab.replace('|', '\\|') + ' | ' + ' | '.join(
            (p.get(lab, '—') if cols[i] is not None else 'NA').replace('|', '\\|') for i, p in enumerate(per)) + ' |')
    md.append('')


def rel(x, ref):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return 'NA'
    return '超过' if x > ref else '未超过'


def render(own, dadd, dloso, delta, out_md):
    P7 = json.load(open(os.path.join(own, 'report_P7.json'), encoding='utf-8'))
    P8 = json.load(open(os.path.join(own, 'report_P8.json'), encoding='utf-8'))
    md = []
    md.append('### A.1 失败记录（report_P7 `failures`）')
    md.append('')
    md.append('`' + json.dumps(P7.get('failures'), ensure_ascii=False) + '`；report_P7 `delta_mm` = %s。' % f(P7.get('delta_mm')))
    md.append('')
    md.append('### A.2 各策略（report_P7 `policies`；三个系统与三系统平均）')
    md.append('')
    md.append('单元格：点值；"带"行为 98.75% 名义带 [低, 高]，附 se、学生化分位数 q、有效日数；"计数"行为留下的窗口、recording、天数。')
    md.append('')
    for name in P7['policies']:
        e = P7['policies'][name]
        md.append('#### %s' % name)
        md.append('')
        cols = [e['per_system'].get(s) for s in SYS] + [e.get('mean_of_systems')]
        table(cols, list(SYS) + ['三系统平均'], md)
    md.append('`notes`：')
    md.append('')
    for k, v in P7.get('notes', {}).items():
        md.append('- `%s`：%s' % (k, v))
    md.append('')
    md.append('### A.3 θ1–θ4（三系统平均，report_P7 `theta`）')
    md.append('')
    md.append('"超过" = 严格大于；点值与带下端分别对 0 和 Δ = %s mm 比较，带上端也列出。' % f(delta))
    md.append('')
    md.append('| θ | 点值 | 名义带 | 点值对 0 | 点值对 Δ | 带下端对 0 | 带下端对 Δ | 带上端对 0 | 带上端对 Δ |')
    md.append('|---|---|---|---|---|---|---|---|---|')
    for k in ('theta1', 'theta2', 'theta3', 'theta4'):
        t = P7.get('theta', {}).get(k)
        if t is None:
            md.append('| %s | NA | | | | | | | |' % k)
            continue
        v = t.get('value')
        b = t.get('band', {})
        lo = b.get('low') if b.get('usable') else None
        hi = b.get('high') if b.get('usable') else None
        md.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            k, f(v), band_str(b), rel(v, 0.0), rel(v, delta), rel(lo, 0.0) if b.get('usable') else '带不可用',
            rel(lo, delta) if b.get('usable') else '带不可用', rel(hi, 0.0) if b.get('usable') else '带不可用',
            rel(hi, delta) if b.get('usable') else '带不可用'))
    md.append('')
    md.append('### A.4 阳性对照（report_P7 `positive_control`）')
    md.append('')
    pc = P7.get('positive_control')
    md.append('```json')
    md.append(json.dumps(pc, ensure_ascii=False, indent=1, sort_keys=True))
    md.append('```')
    md.append('')
    md.append('### A.5 B*（report_P7 `B_star`）')
    md.append('')
    bs = P7.get('B_star')
    if bs is None:
        md.append('report_P7 中没有 `B_star`。')
    else:
        md.append('B* = **%s**；matched recording %s 个，窗口 %s 个；note：%s。' % (
            bs.get('B_star'), bs.get('matched_recordings'), bs.get('matched_windows'), bs.get('note')))
        md.append('')
        md.append('| 候选 | 20261006 | 20261007 | 20261008 | 三系统平均（日等权 Top-1 ADE，mm） |')
        md.append('|---|---|---|---|---|')
        for k, v in bs['table'].items():
            md.append('| %s | %s | %s |' % (k, ' | '.join(f(x) for x in v['per_system_top1_ade']), f(v['mean'])))
    md.append('')
    md.append('### A.6 P8（report_P8.json）')
    md.append('')
    md.append('report_P8 没有三系统平均字段（代码只按系统输出），本报告不另算。')
    md.append('')
    for blk in ('E_sel', 'E_prox'):
        md.append('#### %s' % blk)
        md.append('')
        cols = [P8.get(blk, {}).get(s) for s in SYS]
        table(cols, list(SYS), md)
    md.append('#### 迁移表（行 = 选择器系统，列 = 预测器系统；U，mm）')
    md.append('')
    for p, m in P8.get('migration', {}).items():
        md.append('%s：' % p)
        md.append('')
        md.append('| 选择器 \\ 预测器 | ' + ' | '.join(str(x) for x in m['cols_predictor_system']) + ' |')
        md.append('|---|---|---|---|')
        for r, row in zip(m['rows_selector_system'], m['U']):
            md.append('| %s | %s |' % (r, ' | '.join(f(x) for x in row)))
        md.append('')
    md.append('### A.7 选择记录（`selection/*.json`：各外折与最终的 T*、τ*）')
    md.append('')
    md.append('| 策略 | 系统 | 外折 | outer_seed / final_seed | T* | τ* | 网格点 | 候选 U | 出手率 | 出手数 | S 大小 | 候选数 |')
    md.append('|---|---|---|---|---|---|---|---|---|---|---|---|')
    sel_dir = os.path.join(own, 'selection')
    for fn in sorted(os.listdir(sel_dir)):
        r = json.load(open(os.path.join(sel_dir, fn), encoding='utf-8'))
        pol, s = fn[:-5].rsplit('_s', 1)
        for n in r['nested']:
            c = n['chosen']
            md.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
                pol, s, n['outer_fold'], n.get('outer_seed', ''), f(c.get('T')), f(c.get('tau')), c.get('grid'),
                f(c.get('U')), f(c.get('rate')), c.get('acted'), c.get('S_size'), len(n.get('candidates', []))))
        fin = r.get('final')
        if fin:
            c = fin['chosen']
            md.append('| %s | %s | 最终 | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
                pol, s, fin.get('final_seed', ''), f(c.get('T')), f(c.get('tau')), c.get('grid'), f(c.get('U')),
                f(c.get('rate')), c.get('acted'), c.get('S_size'), len(fin.get('candidates', []))))
    md.append('')
    # ---------------------------------------------------------------- diagnostics
    for tag, dd in (('V-add（`diag_additive`）', dadd), ('V-loso（`diag_loso_mean`）', dloso)):
        D = json.load(open(os.path.join(dd, 'report_diag.json'), encoding='utf-8'))
        md.append('### B. 诊断 %s：`%s`' % (tag, D.get('diagnostic_id')))
        md.append('')
        md.append('label_variant `%s`；addendum_04_sha256 `%s`；delta_mm %s；failures `%s`。' % (
            D.get('label_variant'), D.get('addendum_04_sha256'), f(D.get('delta_mm')),
            json.dumps(D.get('failures'), ensure_ascii=False)))
        md.append('')
        cols = []
        for s in SYS:
            x = D['per_system'].get(s)
            cols.append(None if x is None else {k: v for k, v in x.items() if k != '4_selections'})
        cols.append(D.get('mean_of_systems'))
        table(cols, list(SYS) + ['三系统平均'], md)
        md.append('各外折选择（`4_selections`）：')
        md.append('')
        md.append('| 系统 | 外折 | outer_seed | T* | τ* | 网格点 | 内层 U | 内层出手率 | 其余键 |')
        md.append('|---|---|---|---|---|---|---|---|---|')
        for s in SYS:
            x = D['per_system'].get(s) or {}
            for n in x.get('4_selections', []):
                rest = {k: v for k, v in n.items() if k not in ('outer_fold', 'outer_seed', 'T_star', 'tau_star', 'grid', 'U_inner', 'rate_inner')}
                md.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
                    s, n.get('outer_fold'), n.get('outer_seed'), f(n.get('T_star')), f(n.get('tau_star')), n.get('grid'),
                    f(n.get('U_inner')), f(n.get('rate_inner')), json.dumps(rest, ensure_ascii=False) if rest else ''))
        md.append('')
        md.append('`notes`：')
        md.append('')
        for k, v in D.get('notes', {}).items():
            md.append('- `%s`：%s' % (k, v))
        md.append('')
        md.append('逐日配对差 δ（mm）：`%s/paired_diff_days.csv`（下表为该文件原样）。' % os.path.basename(dd.rstrip('/\\')))
        md.append('')
        with open(os.path.join(dd, 'paired_diff_days.csv'), encoding='utf-8') as fh:
            lines = [l.rstrip('\n').split(',') for l in fh if l.strip()]
        md.append('| ' + ' | '.join(lines[0]) + ' |')
        md.append('|---' * len(lines[0]) + '|')
        for l in lines[1:]:
            md.append('| ' + ' | '.join(l) + ' |')
        md.append('')
    with open(out_md, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(md) + '\n')


if __name__ == '__main__':
    render(sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5])
