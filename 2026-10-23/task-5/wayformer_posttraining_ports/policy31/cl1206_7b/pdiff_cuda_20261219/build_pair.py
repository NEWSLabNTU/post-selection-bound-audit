"""PC only, offline. Writes the cuda:0 drafts next to this file. Opens pinned local text files only.
Set A = the base named by the dispatch (fit241, C10-C12). Set B = the CL1302/CL1307 candidate base (wf1302b), unlock still UNBOUND.
Nothing is signed, released or sent. Existing files are never written: every output is created with mode 'x'.
"""
import ast, csv, hashlib, io, json, sys
from pathlib import Path as P

Z = P(__file__).resolve().parent
W = Z.parent                                  # ...\cl1206_7b
T = Z.parents[3]                              # T5
SEEDS = (20261006, 20261007, 20261008)
REAL = 'cl449/realbind.py'
CPU = {'device': 'cpu', 'device_name': 'cpu', 'cuda_visible_devices': ''}
GPU = {'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'cuda_visible_devices': '0'}
PIN = {
    W/'fit241/20261006.json': '1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885',
    W/'fit241/20261007.json': '564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96',
    W/'fit241/20261008.json': 'ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338',
    W/'fit241/launch241.py': '4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7',
    W/'fit241/code/cl449/realbind.py': '6a1555a5d543e31b6532949d2f4a8ff2e7b85ed603bf9e6fedb63e7de8b1667f',
    T/'cl1302_keyan10_preparation/site/b/launch241.py': '53bf07b77d97fe5b47f9bdc7aeb76cbcfdb73a3d52f9806b445288e5b7d96329',
    T/'cl1302_keyan10_preparation/site/b/cl449/realbind.py': '8cebd72c0084ccc96a83277625c10812894f643e87099d461ac59b9cf39550b5',
    T/'cl1307_keyan10/nuplan/RECHECK.tsv': '4ab83041fad58bf6d93eeab66544a5d857f00bc0226c5429444b32ef2a54c97c',
    T/'cl1307_keyan10/nuplan/verify_binding.py': '563a792984fce68b266c05a4c7ec840253f640a3d7e32c7ef6680402b56ffcf7',
    W/'cl1308_local/caller241.py': '5679aad9f04afc64d1caf9fde863c0aeb010ab351477e6e0284442310183ed78',
}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(ok, why):
    if not ok:
        raise SystemExit('STOP ' + str(why))


def read(p):
    b = p.read_bytes()
    h = sha(b)
    need(h == PIN[p], p)
    print('IN   %s  %s' % (h, p.relative_to(T)))
    return b


def write(name, b):
    p = Z/name
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('xb') as f:
        f.write(b)
    print('OUT  %s  %s' % (sha(b), p.relative_to(T)))
    return sha(b)


def enc(b):
    return (json.dumps(b, sort_keys=True, separators=(',', ':')) + '\n').encode()


def once(text, old, new):
    need(text.count(old) == 1, 'expected one occurrence: %r' % old[:80])
    return text.replace(old, new)


def to_gpu(runtime):
    need({k: runtime[k] for k in CPU} == CPU, 'base runtime is not the cpu one')
    return dict(runtime, **GPU)


def realbind(raw):
    """Only the runtime entry of each seed changes; line 1 is re-emitted with repr, the rest is kept byte for byte."""
    head, rest = raw.decode('utf-8').split('\n', 1)
    table = ast.literal_eval(head[len('EXPECTED = '):])
    need(head == 'EXPECTED = ' + repr(table) and set(table) == set(SEEDS), 'realbind line 1')
    new = {s: {k: (to_gpu(v) if k == 'runtime' else v) for k, v in table[s].items()} for s in table}
    return table, new, ('EXPECTED = ' + repr(new) + '\n' + rest).encode('utf-8')


def runtime_line(runtime):
    return 'RUNTIME=' + repr(runtime) + '\n'


def launcher(raw, runtime):
    s = raw.decode('utf-8')
    base = next(l for l in s.split('\n') if l.startswith('BASE='))
    s = once(s, base + '\n', base + '\n' + runtime_line(runtime))
    s = once(s, "b['runtime']['device']=='cpu'", "b['runtime']==RUNTIME")
    return s.encode('utf-8')


def manifest(code, order):
    return sha(''.join('%s  %s\n' % (code[n], n) for n in order).encode('ascii'))


def main():
    need(len(sys.argv) == 1, 'no arguments')
    need(not (Z/'setA').exists() and not (Z/'setB').exists(), 'output exists')
    src = {p: read(p) for p in PIN}
    rows = list(csv.DictReader(io.StringIO(src[T/'cl1307_keyan10/nuplan/RECHECK.tsv'].decode('utf-8-sig')), delimiter='\t'))
    order = [r['member'] for r in rows]
    need(len(order) == len(set(order)) == 43, 'members')
    summary = {}
    # ---------------------------------------------------------------- set A: dispatch base
    old, new, rb = realbind(src[W/'fit241/code/cl449/realbind.py'])
    rt = new[SEEDS[0]]['runtime']
    need(all(new[s]['runtime'] == rt for s in SEEDS), 'runtime differs between seeds')
    h_rb = write('setA/cl449/realbind.py', rb)
    h_l = write('setA/launch241.py', launcher(src[W/'fit241/launch241.py'], rt))
    for s in SEEDS:
        raw = src[W/('fit241/%d.json' % s)]
        b = json.loads(raw)
        need(enc(b) == raw, 'serialisation of the base binding')
        need({k: v for k, v in b.items() if k != 'code'} == old[s], 'base binding against realbind')
        need(set(b['code']) == set(order), 'code members')
        b['runtime'] = to_gpu(b['runtime'])
        b['code'][REAL] = h_rb
        summary['A_%d' % s] = dict(binding=write('setA/%d.json' % s, enc(b)), code_manifest=manifest(b['code'], order))
    summary['A'] = dict(realbind=h_rb, launcher=h_l)
    # ---------------------------------------------------------------- set B: current candidate base
    old, new, rb = realbind(src[T/'cl1302_keyan10_preparation/site/b/cl449/realbind.py'])
    need(all(new[s]['runtime'] == rt for s in SEEDS), 'runtime differs between sets')
    code = {}
    for r in rows:
        p = P(r['origin'])
        need(sha(p.read_bytes()) == r['candidate_sha'], r['member'])
        code[r['member']] = r['candidate_sha']
    print('IN   43 candidate members recomputed, all equal to RECHECK candidate_sha')
    h_rb = write('setB/cl449/realbind.py', rb)
    h_l = write('setB/launch241.py', launcher(src[T/'cl1302_keyan10_preparation/site/b/launch241.py'], rt))
    for s in SEEDS:
        cpu = dict(old[s], code=dict(code))
        gpu = dict(new[s], code=dict(code, **{REAL: h_rb}))
        need(cpu['labels']['unlock_sha256'] == 'UNBOUND', 'unlock placeholder')
        summary['B_%d' % s] = dict(cpu_projection=write('setB/cpu_projection/%d.json' % s, enc(cpu)),
                                   binding=write('setB/%d.json' % s, enc(gpu)),
                                   code_manifest=manifest(gpu['code'], order))
    v = src[T/'cl1307_keyan10/nuplan/verify_binding.py'].decode('utf-8')
    v = once(v, '53bf07b77d97fe5b47f9bdc7aeb76cbcfdb73a3d52f9806b445288e5b7d96329', h_l)
    v = once(v, "b['runtime']['device']=='cpu'", "b['runtime']==RUNTIME")
    v = once(v, 'from hashlib import sha256\n', 'from hashlib import sha256\n' + runtime_line(rt))
    c = src[W/'cl1308_local/caller241.py'].decode('utf-8')
    c = once(c, '8cebd72c0084ccc96a83277625c10812894f643e87099d461ac59b9cf39550b5', h_rb)
    c = once(c, "b['runtime']['threads']==4 and b['runtime']['cuda_visible_devices']==''", "b['runtime']==RUNTIME")
    c = once(c, "HOST = 'newslab-server-241'\n", "HOST = 'newslab-server-241'\n" + runtime_line(rt))
    summary['B'] = dict(realbind=h_rb, launcher=h_l, verify_binding=write('setB/verify_binding.py', v.encode('utf-8')),
                        caller=write('setB/caller241.py', c.encode('utf-8')))
    write('SUMMARY.json', (json.dumps(summary, indent=1, sort_keys=True) + '\n').encode())
    print('RESULT: BUILT')


if __name__ == '__main__':
    main()
