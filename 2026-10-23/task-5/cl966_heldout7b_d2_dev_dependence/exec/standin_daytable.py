"""CL966 segment A, local stand-in (own tooling, not an acceptance check): a day table with 40 invented vehicle-day
names whose group / vehicle / date structure reproduces f1_cluster_structure.json (counts, the spanning date
2021.10.04 and the spanning vehicles veh-35, veh-47), and random theta values.  Used only to walk d2_f1.py and
d2_selftest_f1.py locally before the one server rehearsal.  No real name, no label.
usage: python -I -B standin_daytable.py OUT.csv
"""
import csv
import sys

import numpy as np

PLAN = {
    'boston': [('veh-90', ['2021.01.01', '2021.01.02', '2021.01.03', '2021.01.04'])],
    'pittsburgh': [('veh-35', ['2021.02.01', '2021.02.02']), ('veh-91', ['2021.02.03'])],
    'singapore': [('veh-47', ['2021.10.04']), ('veh-92', ['2021.03.01', '2021.03.02']),
                  ('veh-93', ['2021.03.03', '2021.03.04', '2021.03.05'])],
    '未认证': [('veh-94', ['2021.04.01']), ('veh-95', ['2021.04.01']), ('veh-96', ['2021.04.02', '2021.04.03'])],
    'las_vegas': [('veh-35', ['2021.10.04', '2021.05.01', '2021.05.02']),
                  ('veh-47', ['2021.05.03', '2021.05.04', '2021.05.05']),
                  ('veh-97', ['2021.05.06', '2021.05.07', '2021.05.08', '2021.05.01']),
                  ('veh-98', ['2021.05.09', '2021.05.10', '2021.05.11', '2021.05.02']),
                  ('veh-99', ['2021.05.12', '2021.05.13', '2021.05.14', '2021.05.03']),
                  ('veh-100', ['2021.05.15', '2021.05.16', '2021.05.04']),
                  ('veh-101', ['2021.05.17', '2021.05.18'])],
}


def main(out):
    rows = []
    for city, vs in PLAN.items():
        for veh, dates in vs:
            for d in dates:
                rows.append((d + '_' + veh, city))
    rows.sort(key=lambda r: r[0].encode('utf-8'))
    assert len(rows) == 40 and len({r[0] for r in rows}) == 40
    rng = np.random.default_rng(7)
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['system', 'vehicle_day', 'city_stratum', 'theta1', 'theta2', 'theta3', 'theta4'])
        for sc in ('20261006', '20261007', '20261008'):
            for vd, city in rows:
                w.writerow([sc, vd, city] + [repr(float(x)) for x in rng.normal(0.0, 1.0, 4)])
    print('wrote', out)


if __name__ == '__main__':
    main(sys.argv[1])
