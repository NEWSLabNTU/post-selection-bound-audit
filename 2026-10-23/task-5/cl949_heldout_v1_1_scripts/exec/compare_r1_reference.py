import json
import math
import sys
from pathlib import Path


def main(path):
    data = json.loads(path.read_text(encoding='utf-8'))
    systems = ('20261006', '20261007', '20261008')
    rows = [data['systems'][s]['S-PI-med']['top20'] for s in systems]
    avg = data['average']['S-PI-med']['top20']
    print('system counts:', [row['n'] for row in rows], 'CL900 average count:', avg['n'])
    for key, n, d in (('pi', 'group_weight', 'acted_weight'),
                      ('sigma', 'group_displacement_mass_mm', 'acted_displacement_mass_mm')):
        per_system = [row[key] for row in rows]
        registered = math.fsum(per_system) / len(rows)
        pooled = math.fsum(row[n] for row in rows) / math.fsum(row[d] for row in rows)
        print(f'{key}: v1.1={registered:.15f} CL900={avg[key]:.15f} '
              f'ratio_of_means={pooled:.15f} difference={registered - avg[key]:+.15f}')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
