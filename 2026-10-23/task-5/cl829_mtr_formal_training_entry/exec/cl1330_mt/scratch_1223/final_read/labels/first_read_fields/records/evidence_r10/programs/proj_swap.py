"""F_projection with the switch and stay parts exchanged, or a part changed, everything stated consistently: accepted?"""
import sys, json, shutil
from kit import *
src = T40 / 's06'; out = R / 'proj_swap2'; out.mkdir()
def variant(name, change, arms=('F_projection',)):
    f = out / name; shutil.copytree(src, f, ignore=shutil.ignore_patterns('later*'))
    for arm in arms:
        line, _, rest = (f / arm).read_bytes().partition(b'\n'); h = json.loads(line); change(h); (f / arm).write_bytes(staged.wire(h) + rest)
    r = K.verdict(f); print('%-52s exit %d F %s C %s %s' % (name, r[0], r[1], r[2], r[3])); return f
p = json.loads((src / 'F_projection').read_bytes())['document']
print('primary', p['point']['primary']); print('switch', p['point']['variants']['switch']); print('stay', p['point']['variants']['stay'])
print({k: v for k, v in p['support'].items() if k != 'companion'}); print(p['raw_id'])
def swap(h):
    x = h['document']; v, n = x['point']['variants'], x['support']
    v['switch'], v['stay'] = v['stay'], v['switch']
    for q in ('L', 'Kp'): n['switch_' + q], n['stay_' + q] = n['stay_' + q], n['switch_' + q]
variant('switch and stay exchanged', swap)
def more(h):
    c = h['document']['point']['variants']['switch']; c['losses'] += 40; c['L'] = c['loss_hits'] / c['losses']
variant('40 more losses in switch, L follows', more)
def same(h):
    v = h['document']['point']['variants']; v['switch'] = dict(v['top1'])
variant('switch is a copy of top1', same)
def raw(h):
    r = h['document']['raw_id']; r['switched'], r['entered'] = r['entered'], r['switched']
variant('raw-ID, switched and entered exchanged', raw)
def hits(h):
    c = h['document']['point']['primary']; c['loss_hits'] -= 1; c['L'] = c['loss_hits'] / c['losses']
variant('primary, one hit fewer, L follows', hits)
def more_hits(h):
    c = h['document']['point']['variants']['switch']; c['loss_hits'] = c['losses'] + 5; c['L'] = c['loss_hits'] / c['losses']
variant('switch, more hits than losses, L above 1', more_hits)
# the gate: numbers that contradict it, the same in all three records
def gate(h): h['gate'].update(high=5.0)
variant('gate passed with an upper limit of +5 mm', gate, ('F_product', 'F_statistics', 'F_acted'))
def gate2(h): h['gate'].update(point=h['gate']['point'] - 100, low=h['gate']['low'] - 100)
variant('gate point and low moved by 100 mm', gate2, ('F_product', 'F_statistics', 'F_acted'))
print(json.loads((src / 'F_product').read_bytes().split(b'\n')[0])['gate'], json.loads((src / 'F_statistics').read_bytes().split(b'\n')[0])['table']['model_minus_CV'])
