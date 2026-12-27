"""CL1187 section 2 item 2: are the model inputs independent of the seed? Builds every input of the bound arms for the given windows with the entry's own plan / apply / make_input after setting every random generator to each of the three seeds, and compares the digests of all inputs; also lists where the entry uses its --seed argument.
Usage: seed_free.py <entry n0_ledger_r4.py> <inputs> <windows file> <scratch, new> <out.json, new>. Must-fail: one draw taken from the generator that the seed sets gives different digests."""
import gzip, hashlib, importlib.util, json, random, sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np, torch
E, N, W, S, O = map(Path, sys.argv[1:6]); spec = importlib.util.spec_from_file_location('n0', E); n0 = importlib.util.module_from_spec(spec); spec.loader.exec_module(n0); S.mkdir()
path = n0.Dense(SimpleNamespace(model='densetnt'), S); rows = [json.loads(x) for x in (N / 'windows.jsonl').read_text().splitlines()]; index = n0.window_indices(rows); by = {r['window_id']: r for r in rows}
def one(item):
    h = hashlib.sha256()
    for k in sorted(item):
        v = item[k]; h.update(k.encode()); h.update((str(v.dtype) + str(v.shape)).encode() + v.tobytes() if isinstance(v, np.ndarray) else repr(sorted(vars(v).items()) if hasattr(v, '__dict__') else v).encode())
    return h.hexdigest()
res, extra = {}, {}
for seed in (20261006, 20261007, 20261008):
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed); h, c = hashlib.sha256(), 0
    for w in W.read_text().split():
        row = by[w]; ctx = path.window(gzip.decompress((N / row['payload']).read_bytes()), row)
        for product, amp in (('N1', 0.), ('N1b', 0.), ('N2', 0.), ('N1', .1), ('N1b', .1), ('N2', .01), ('N2', .1)):
            off, items = n0.plan(row, product, amp, index[row['scenario_id']]); saved = path.apply(ctx, off)
            for key, roster, _, _, o in items: h.update(f'{w}|{product}|{amp}|{key}|{one(path.make_input(ctx, roster, o))}'.encode()); c += 1
            path.restore(ctx, saved)
    res[seed] = [c, h.hexdigest()]; extra[seed] = hashlib.sha256(h.digest() + np.random.random(1).tobytes()).hexdigest()
uses = [f'{i}: {x.strip()[:150]}' for i, x in enumerate(E.read_text().splitlines(), 1) if 'args.seed' in x or "'--seed'" in x]
doc = dict(result='PASS' if len({tuple(v) for v in res.values()}) == 1 and len(set(extra.values())) == 3 else 'FAIL', inputs_and_digest=res, must_fail='fails as required' if len(set(extra.values())) == 3 else 'DID NOT FAIL', seed_used_at=uses); O.open('x').write(json.dumps(doc, indent=1)); print('SEED_FREE', json.dumps(doc))
