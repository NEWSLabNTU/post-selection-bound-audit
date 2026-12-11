"""CL992 design page: W4 and W2 of the opened AutoBot WOMD readings, their 95% band half-widths and the ratio to Delta_W.
usage: python -I -B design_numbers_02.py <READINGS.json>
Reads endpoints/W4, endpoints/W2 (point, A95, state) and thresholds/delta_W_mm; writes nothing.
"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
dw = d['thresholds']['delta_W_mm']
print('delta_W_mm', round(dw, 6))
for k in ('W4', 'W2'):
    e = d['endpoints'][k]
    lo, hi = e['A95']
    hw = (hi - lo) / 2
    print(k, 'point', round(e['point'], 6), 'A95', round(lo, 6), round(hi, 6), 'state', e['state'],
          'half_width', round(hw, 3), 'half_width_over_delta_W', round(hw / dw, 3))
