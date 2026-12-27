"""My trial of a repair, on my copy only: where the last state does not name every sealed record, close() builds it from the sealed files and the STORE lines."""
import sys
from pathlib import Path
R = Path(sys.argv[1])
def change(name, *pairs):
    p = R / name; t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a)
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
change('seed41.py',
 ("def close(rel, seed):\n", '''def last(r, rel, seed):
    """The last state, or, where records were sealed after it, one made from the files themselves; each must have the digest of its STORE line."""
    states = sorted(r.admin.glob('STATE_%d_*.json' % seed), key=lambda p: int(p.stem.split('_')[2]))
    x = read_json(states[-1]) if states else None
    bases = [b for b in (r.records(seed), r.records(seed, True) if r.spare else None) if b and b.exists()]
    stages = sorted(r.records(seed).glob('stage_*'))
    need(stages, 'nothing_to_close')
    folders = [stages[-1]] + sorted((f for b in bases for f in b.glob('finish_*')), key=lambda f: f.name)
    lines = [json.loads(l) for a in (r.admin, r.spare) if a and (a / ('STORE_%d.jsonl' % seed)).exists() for l in (a / ('STORE_%d.jsonl' % seed)).read_bytes().splitlines()]
    told = {(l['arm'], l['sha256']) for l in lines if l['event'] == 'sealed'}
    got = {p.name: sha(p.read_bytes()) for f in folders for p in f.iterdir() if store41.named(p.name)}
    need(set(got.items()) <= told and staged.kept(got, 'F_product'), 'nothing_to_close')
    if x and x['handed']['receipts'] == got:
        return x
    doc = lambda arm: json.loads(next(p for f in folders for p in [f / staged.kept(got, arm)] if p.exists()).read_bytes().partition(b'\\n')[0])['document']
    due = ('F_product', 'F_statistics', 'F_acted') + staged.THREE + (('C_product', 'C_profile') if 'C' in got else ())
    is_open = [a for a in due if staged.kept(got, a) is None or a in staged.WHERE and not staged.settled(doc(a))]
    item12 = doc('F_projection')['donor_sequence']['item12_sha256'] if staged.kept(got, 'F_projection') else None
    return dict(release=rel.sha, seed=seed, folders=[str(f) for f in folders], open=is_open, unannotated=x['unannotated'] if x else 'not known', rebuilt=True,
                handed=dict(seed=seed, index=read_json(r.path('PRELABEL', seed))['index'], receipts=got, failure=None if 'C' in got else 'process_ended_in_C', record_error=None,
                            unrecorded={l['arm']: l['kind'] for l in lines if l['event'] == 'failed' and l['arm'] not in got}, item12=item12))


def close(rel, seed):
'''),
 ("    states = sorted(r.admin.glob('STATE_%d_*.json' % seed), key=lambda p: int(p.stem.split('_')[2]))\n    need(states, 'nothing_to_close')\n    x = read_json(states[-1])\n    need(x['release']",
  "    x = last(r, rel, seed)\n    need(x['release']"),
 ("import staged_r10 as staged\n", "import staged_r10 as staged\nimport store41\n"))
change('parent41.py', ("any(r.admin.glob('STATE_%s_*.json' % name))", "any(r.admin.glob('STATE_%s_*.json' % name)) or any((r.root / ('records_%s' % name)).glob('stage_*/F_product*'))"))
