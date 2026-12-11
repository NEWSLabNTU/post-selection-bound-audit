"""CL966 segment B: render f1_summary.csv as two Markdown tables (4 significant digits) for the report.  Local, read-only.
usage: python -I -B render_f1_table.py F1_SUMMARY.csv OUT.md TAG
"""
import csv
import sys


def g(x):
    return '%.4g' % float(x) if x not in ('', None) else 'NA'


def main(a):
    rows = list(csv.DictReader(open(a[1], newline='', encoding='utf-8')))
    tag = a[3]
    out = ['| 范围 | θ | 点值 (mm) | SE_2A | SE_2B | SE_日 | DE_veh | DE_date | NA |', '|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        out.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s' % (
            r['scope'], r['theta'], g(r['point']), g(r['SE_2A']), g(r['SE_2B']), g(r['SE_day']), g(r['DE_veh']),
            g(r['DE_date']), r['NA_reasons'] or '无', tag))
    out += ['', '| 范围 | θ | 2E 车辆：变化范围 (mm) | 最大影响车辆 | 2E 日期：变化范围 (mm) | 最大影响日期 |',
            '|---|---|---|---|---|---|']
    for r in rows:
        out.append('| %s | %s | %s 至 %s | %s | %s 至 %s | %s | %s' % (
            r['scope'], r['theta'], g(r['2E_vehicle_change_min']), g(r['2E_vehicle_change_max']), r['2E_vehicle_max_unit'],
            g(r['2E_date_change_min']), g(r['2E_date_change_max']), r['2E_date_max_unit'], tag))
    open(a[2], 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main(sys.argv)
