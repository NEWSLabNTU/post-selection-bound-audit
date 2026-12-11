"""CL966 segment B: render f1_summary.csv as two Markdown tables (4 significant digits) for the report.  Local, read-only.
Supersedes render_f1_table.py: 2E range ends are rounded outward (min down, max up); the tag sits inside the last cell.
usage: python -I -B render_f1_table_r2.py F1_SUMMARY.csv OUT.md TAG
"""
import csv
import math
import sys


def g(x):
    return '%.4g' % float(x) if x not in ('', None) else 'NA'


def outward(x, up):
    v = float(x)
    if v == 0.0:
        return '0'
    e = math.floor(math.log10(abs(v))) - 3          # 4 significant digits
    q = 10.0 ** e
    r = (math.ceil(v / q) if up else math.floor(v / q)) * q
    return '%.4g' % r


def main(a):
    rows = list(csv.DictReader(open(a[1], newline='', encoding='utf-8')))
    tag = a[3]
    out = ['| 范围 | θ | 点值 (mm) | SE_2A | SE_2B | SE_日 | DE_veh | DE_date | NA |', '|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        out.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s %s |' % (
            r['scope'], r['theta'], g(r['point']), g(r['SE_2A']), g(r['SE_2B']), g(r['SE_day']), g(r['DE_veh']),
            g(r['DE_date']), r['NA_reasons'] or '无', tag))
    out += ['', '| 范围 | θ | 2E 车辆：变化范围 (mm) | 最大影响车辆 | 2E 日期：变化范围 (mm) | 最大影响日期 |',
            '|---|---|---|---|---|---|']
    for r in rows:
        out.append('| %s | %s | %s 至 %s | %s | %s 至 %s | %s %s |' % (
            r['scope'], r['theta'], outward(r['2E_vehicle_change_min'], False), outward(r['2E_vehicle_change_max'], True),
            r['2E_vehicle_max_unit'], outward(r['2E_date_change_min'], False), outward(r['2E_date_change_max'], True),
            r['2E_date_max_unit'], tag))
    open(a[2], 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
