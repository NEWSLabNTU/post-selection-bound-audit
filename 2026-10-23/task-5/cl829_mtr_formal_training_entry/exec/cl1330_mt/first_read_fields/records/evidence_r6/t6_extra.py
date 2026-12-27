"""check_extra34: altered joint members with an exit record that names their bytes (as the writer would after a wrong build)."""
from common2 import *
import copy, shutil, check_extra34 as X
import mtr_sink34 as sink
N = sink.NAMES
base = HERE / 't6'; base.mkdir()
J = lambda p: json.loads(Path(p).read_bytes())
A = SEALED / 'jointA/aggregate'; B = SEALED / 'jointB/aggregate'
def load(root): return {k: J(root / N[k]) for k in ('projection', 'profile', 'endpoint', 'statistics', 'exit')}
good, two = load(A), load(B)
def test(name, body, change, windows=d.n):
    x = copy.deepcopy(body); change(x)
    f = base / str(len(list(base.iterdir()))); f.mkdir()
    for k in ('projection', 'profile', 'endpoint', 'statistics'):
        (f / N[k]).write_bytes(sink.wire(x[k])); x['exit'][k] = d.H((f / N[k]).read_bytes())
    (f / N['exit']).write_bytes(sink.wire(x['exit']))
    code, bad, held = X.verdict(f, windows)
    print('%-9s %s %s' % ('refused' if code == 1 else 'ACCEPTED', name, bad[:3]))
    return code, bad, held
s6, s7, s8 = '20261006', '20261007', '20261008'
test('unchanged, three passers', good, lambda x: None); test('unchanged, two passers', two, lambda x: None)
fde = [float(k) for k in range(d.n)]
print('--- a list with one value per window')
test('endpoint, top level', good, lambda x: x['endpoint'].update(FDE_of_windows=fde))
test('endpoint, inside a seed', good, lambda x: x['endpoint']['seeds'][s6].update(FDE_of_windows=fde))
test('endpoint, inside a pooled cell', good, lambda x: x['endpoint']['pooled']['E_FDE'].update(FDE_of_windows=fde))
test('profile, inside a seed', good, lambda x: x['profile']['seeds'][s6].update(FDE_of_windows=fde))
test('projection, under records', good, lambda x: x['projection'].update(records={s6: {'FDE_of_windows': fde}}))
test('projection, inside a seed', good, lambda x: x['projection']['seeds'][s6].update(FDE_of_windows=fde))
test('projection, inside raw_id', good, lambda x: x['projection']['seeds'][s6]['raw_id'].update(FDE_of_windows=fde))
test('statistics, top level', good, lambda x: x['statistics'].update(FDE_of_windows=fde))
import check_statistics31
f = base / 'stat.json'; y = copy.deepcopy(good['statistics']); y['FDE_of_windows'] = fde; f.write_bytes(sink.wire(y))
print('   check_statistics31 on that statistics member: code', check_statistics31.verdict(f)[0])
print('--- pooled band')
P = lambda x: x['endpoint']['pooled']
for k in ('E_FDE', 'H_FDE', 'W2_FDE'): print('   ', k, {q: P(good)[k][q] for q in ('point', 'ci95')}, 'se of seeds', [good['endpoint']['seeds'][s]['cells'][k]['se_mm'] for s in (s6, s7, s8)])
test('band moved by 1 m, point outside it', good, lambda x: P(x)['E_FDE'].update(ci95=[v + 1000 for v in P(x)['E_FDE']['ci95']]))
test('band of H given to E', good, lambda x: P(x)['E_FDE'].update(ci95=P(x)['H_FDE']['ci95']))
rep = np.array(J(SEALED/'s06'/'F_endpoint')['document']['replicates'])
test('band of seed 06 alone in place of the pooled one', good, lambda x: [P(x)[k].update(ci95=np.quantile(rep[:, j], [.025, .975]).tolist()) for j, k in enumerate(('E_FDE','H_FDE','Hdel_FDE','W4_FDE','W2_FDE'))])
reps = [np.array(J(SEALED/q/'F_endpoint')['document']['replicates'])[:, :3] for q in ('s06', 's07_refused', 's08')]
test('two passers: E, H, Hdel band taken over all three seeds, the refused one included', two, lambda x: [P(x)[k].update(ci95=np.quantile(np.mean(reps, 0)[:, j], [.025, .975]).tolist()) for j, k in enumerate(('E_FDE','H_FDE','Hdel_FDE'))])
print('--- another seed, renamed')
test('endpoint: passers 06 and 07 exchanged and renamed', good, lambda x: x['endpoint']['seeds'].update({s6: dict(good['endpoint']['seeds'][s7], seed=int(s6)), s7: dict(good['endpoint']['seeds'][s6], seed=int(s7))}))
test('endpoint: H cell of 07 stands in 06, pooled made from it', good, lambda x: (x['endpoint']['seeds'][s6]['cells'].update(H_FDE=good['endpoint']['seeds'][s7]['cells']['H_FDE']), P(x)['H_FDE'].update(point=(lambda c: __import__('math').fsum(c)/3)([x['endpoint']['seeds'][s]['cells']['H_FDE']['point'] for s in (s6, s7, s8)]))))
test('profile: 07 stands for 06 in both arms, renamed', good, lambda x: [x['profile'][a].update({s6: dict(good['profile'][a][s7], seed=int(s6))}) for a in ('seeds', 'certificate')])
test('profile: refused seed 07 replaced by 06, renamed', two, lambda x: x['profile']['seeds'].update({s7: dict(two['profile']['seeds'][s6], seed=int(s7), gate='failed: archived, not interpreted')}))
test('endpoint: refused seed gets other values', two, lambda x: x['endpoint']['seeds'][s7]['cells']['E_FDE'].update(point=1e9))
print('--- blanks and fields')
test('projection: support counts blank', good, lambda x: x['projection']['seeds'][s6].update(support=None))
test('profile: unit gone', good, lambda x: x['profile']['seeds'][s6].pop('unit'))
test('profile: unit mm', good, lambda x: x['profile']['seeds'][s6].update(unit='mm'))
test('profile: band of another cell', good, lambda x: x['profile']['seeds'][s6]['cells']['mean64_30_all'].update(A95=[50., 51.]))
test('exit: second read requested', good, lambda x: x['exit'].update(second_read_requested=True))
test('endpoint: records gone', good, lambda x: x['endpoint'].pop('records'))
test('exit: status 6, primary absent', good, lambda x: x['exit'].update(status=6, primary=None))
