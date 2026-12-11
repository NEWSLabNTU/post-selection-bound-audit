"""CL999D walk: per-vehicle-day join of the dev folds city_stratum (from the 241 console record) with the dev list city.
usage: python -B join_folds_city.py FOLDS_CONSOLE_RECORD DEV_LIST_CSV
Prints counts only: days in each, days in both, days whose city_stratum equals the list city, days that differ.
"""
import csv
import sys

folds = {}
for line in open(sys.argv[1], encoding='utf-8'):
    line = line.rstrip('\n')
    if ',' not in line or line.startswith('vehicle_day,') or line.startswith('['):
        continue
    day, city = line.split(',', 1)
    folds[day] = city
dev = {}
for r in csv.DictReader(open(sys.argv[2], encoding='utf-8-sig', newline='')):
    dev.setdefault(r['vehicle_day'], set()).add(r['city'])
both = set(folds) & set(dev)
equal = sum(1 for d in both if dev[d] == {folds[d]})
print('folds days', len(folds), 'dev list days', len(dev), 'in both', len(both),
      'city_stratum equals list city', equal, 'differ', len(both) - equal)
