"""Own attacks: the journal's row descriptors, documents of another seed under a right header, values that nothing ties, incomplete files."""
from common import *
import made35 as d
FDE = [1000.5 + 7.25 * i for i in range(d.n)]
def restamp(src, blobs, arm):
    """The bytes of F changed: every record that names its digest gets the new one, as a writer with this fault would seal them."""
    f = HERE / 'src'; shutil.rmtree(f, ignore_errors=True); shutil.copytree(S / src, f)
    old = {a: H((f / a).read_bytes()) for a in ('F', 'C') if (f / a).exists()}
    (f / arm).write_bytes(blobs)
    if arm == 'F' and 'C' in old:
        (f / 'C').write_bytes((f / 'C').read_bytes().replace(old['F'].encode(), H(blobs).encode(), 1))
    new = {a: H((f / a).read_bytes()) for a in old}
    for p in f.iterdir():
        if p.name not in ('F', 'C') and p.suffix != '.json':
            line, _, rest = p.read_bytes().partition(b'\n')
            for a in old: line = line.replace(old[a].encode(), new[a].encode())
            p.write_bytes(line + b'\n' + rest)
    return f
def row_change(src, arm, change):
    out, i = [], 0
    for r, body in rows((S / src / arm).read_bytes()):
        if body is None: out.append(r); continue
        change(i, r); out.append(wire(r) + body); i += 1
    return restamp(src, b''.join(out), arm)
def J(name, arm, change, src='s06'): case(name, row_change(src, arm, change))
J('control: F written again without a change', 'F', lambda i, r: None)
J('F row: cv_mm is [ADE, FDE of S0]', 'F', lambda i, r: r.update(cv_mm=[r['cv_mm'], FDE[i]]))
J('F row: selected holds FDE of S0', 'F', lambda i, r: r.update(selected=FDE[i]))
J('F row: ix holds FDE of S0', 'F', lambda i, r: r.update(ix=FDE[i]))
J('F row: FDE of every action appended to slots', 'F', lambda i, r: r['slots'].extend([FDE[i]] * r['rows']))
J('F row: outs holds the 30 x 2 future', 'F', lambda i, r: r.update(outs=[[FDE[i], 1.]] * 30))
J('C row: cv_mm is a dict with the FDE', 'C', lambda i, r: r.update(cv_mm=dict(v=r['cv_mm'], last=FDE[i])))
J('C row: FDE appended to outs', 'C', lambda i, r: r['outs'].append(FDE[i]))
J('F of a refused seed: cv_mm is [ADE, FDE]', 'F', lambda i, r: r.update(cv_mm=[r['cv_mm'], FDE[i]]), 's07_refused')
J('F row: every window has the same name', 'F', lambda i, r: r.update(sid='same'), 's07_refused')
J('F row: ix all 0', 'F', lambda i, r: r.update(ix=0))
J('F row: cv_mm of every window missing', 'F', lambda i, r: r.update(cv_mm=None))
print('--- the header of the journal')
def jhead(name, arm, change, src='s06'):
    b = (S / src / arm).read_bytes(); case(name, restamp(src, head(change)(b), arm))
jhead('F header: unit m', 'F', lambda h: h.update(unit='m'))
jhead('F header: menu holds the FDE list', 'F', lambda h: h.update(menu=FDE))
jhead('F header: source holds the FDE list', 'F', lambda h: h.update(source=FDE))
print('--- a document of seed 07 under the header of seed 06')
def doc7(arm):
    other = json.loads((S / 's07' / arm).read_bytes())['document']
    def f(b):
        x = json.loads(b); x['document'] = dict(other, seed=x['document']['seed']); return wire(x)
    return f
for arm in ('F_projection', 'F_profile', 'F_endpoint', 'C_profile'): case(arm + ' of seed 07', 's06', **{arm: doc7(arm)})
case('F_profile and C_profile both of seed 07', 's06', F_profile=doc7('F_profile'), C_profile=doc7('C_profile'))
def doc7r(arm):
    other = json.loads((S / 's08_refused' / arm).read_bytes())['document']
    return lambda b: (lambda x: wire(dict(x, document=dict(other, seed=x['document']['seed']))))(json.loads(b))
for arm in ('F_profile', 'F_endpoint'): case(arm + ' of seed 08, both gates failed', 's07_refused', **{arm: doc7r(arm)})
def tab7(src): return head(lambda h: h.update(table=dict(json.loads((S / src / 'F_statistics').read_bytes().split(b'\n', 1)[0])['table'], E=h['table']['E'])))
case('table of F_statistics of seed 07 except E', 's06', F_statistics=tab7('s07'))
case('item_12a and executed of seed 07', 's06', F_product=head(lambda h: h.update({k: json.loads((S / 's07/F_product').read_bytes().split(b'\n', 1)[0])[k] for k in ('item_12a', 'executed')})))
case('choices of seed 07', 's06', F_statistics=head(lambda h: h.update(choices=json.loads((S / 's07/F_statistics').read_bytes().split(b'\n', 1)[0])['choices'])))
case('W3 of seed 07 with main and second following it', 's06', F_product=arrays(lambda v: (lambda w: (v['main'].__setitem__((slice(None), 1), w), v['second'].__setitem__((slice(None), 1), w),
     v['main'].__setitem__((slice(None), 7), v['main'][:, 0] - w), v['second'].__setitem__((slice(None), 7), v['main'][:, 0] - w), v.update(W3=w)))(K.record((S / 's07/F_product').read_bytes())[1]['W3'].copy())))
case('nine arms of F_statistics other than S, N6 all zero', 's06', F_statistics=arrays(lambda v: [v[k].fill(0) for k in v if k not in ('baseline', 'S|F0', 'N6|F0', 'S_choice')]))
case('main table numbers H, Hdel, model_minus_CV moved by 100 mm', 's06', F_statistics=head(lambda h: [h['table'][k].update(mean=h['table'][k]['mean'] + 100) for k in ('H', 'Hdel', 'model_minus_CV')]))
shutil.rmtree(HERE / 'src', ignore_errors=True)
