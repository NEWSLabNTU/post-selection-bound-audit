"""Assemble a stand-in reader release from separately approved, exact evidence bindings."""
import argparse
import hashlib
import json
import os
from pathlib import Path

GROUPS = frozenset(('cache', 'stage0', 'exclusions', 'folds', 'history_s0', 'original_06', 'original_07',
                    'original_08', 'cl250', 'cl429', 'noise_waves', 'noise_gates', 'population', 'stage_a',
                    'supp04', 'bound_code', 'scorer_cores', 'adapter', 'credentials', 'environment', 'launcher'))


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def canonical(path):
    p = Path(path)
    if not p.is_absolute() or str(p) != os.path.normpath(path):
        raise ValueError('noncanonical path')
    return p


def within(p, root):
    return p == root or root in p.parents


def disjoint(p, protected):
    return not any(within(p, q) or within(q, p) for q in protected)


class Inventory:
    required_groups = GROUPS

    def __init__(self, spec):
        self.protected = tuple(canonical(s) for s in spec['protected_roots'])
        self.roots = tuple(canonical(s) for s in spec['label_free_roots'])
        if not self.roots or not self.protected or any(not disjoint(r, self.protected) for r in self.roots):
            raise ValueError('inventory roots overlap a protected binding')
        if any(r.resolve() != r for r in self.roots):
            raise ValueError('inventory root alias')
        self.leaves = {}
        for row in spec['inventory']:
            p = self.path(row['path'])
            if p in self.leaves or row['group'] not in self.required_groups:
                raise ValueError('duplicate evidence path or unknown group')
            self.leaves[p] = (row['sha256'], row['group'])
        if {g for _, g in self.leaves.values()} != self.required_groups:
            raise ValueError('incomplete positive inventory')

    def path(self, path):
        p = canonical(path)
        if not disjoint(p, self.protected) or not any(r in p.parents for r in self.roots):
            raise ValueError('path outside positive roots')
        return p

    def require(self, path, digest=None, group=None):
        p = self.path(path)
        want, actual_group = self.leaves[p]
        if (digest is not None and digest != want) or (group is not None and group != actual_group):
            raise ValueError('inventory evidence identity')
        return p

    def verify(self):
        for p, (digest, _) in self.leaves.items():
            if p.resolve() != p or not p.is_file() or sha(p) != digest:
                raise ValueError('evidence bytes or path alias')


def pair_records(obj):
    if isinstance(obj, dict):
        for v in obj.values():
            yield from pair_records(v)
    elif isinstance(obj, list):
        if len(obj) == 2 and isinstance(obj[0], str) and isinstance(obj[1], str) and len(obj[1]) == 64:
            yield obj
        else:
            for v in obj:
                yield from pair_records(v)


def build(binding, digest, output, required_items):
    if sha(binding) != digest:
        raise ValueError('binding digest')
    b = json.loads(binding.read_bytes())
    if b['purpose'] != 'CL436-A' or b['mode'] != 'standin':
        raise ValueError('A stand-in binding required')
    inv = Inventory(b)
    run = canonical(b['run_root'])
    out = canonical(str(output))
    if not all(disjoint(p, (*inv.protected, *inv.roots)) for p in (run, out)):
        raise ValueError('run or release output overlaps an input root')
    if run.resolve() != run or os.path.lexists(run) or out.parent.resolve() != out.parent:
        raise ValueError('fresh run root and canonical release output required')
    config = inv.require(b['config']['path'], b['config']['sha256'])
    for k in ('environment', 'candidate_manifest', 'environment_receipt', 't3', 'launch_checker'):
        entry = b[k]
        inv.require(entry['path'], entry['sha256'])
    if set(b['items']) != set(required_items):
        raise ValueError('reader release evidence set')
    for rows in b['items'].values():
        if not rows:
            raise ValueError('empty release item')
        for rec in rows:
            inv.require(rec['path'], rec['sha256'])
    for key in ('user_release_ruling', 'timestamp_record'):
        inv.require(b[key]['path'], b[key]['sha256'])
    inv.verify()
    cfg = json.loads(config.read_bytes())
    if cfg['protected_roots'] != b['protected_roots'] or 'real' in cfg or '_root30' in cfg['noise']:
        raise ValueError('A configuration isolation or synthetic root shortcut')
    origin = canonical(cfg['formal_root'])
    for path, h in pair_records(cfg):
        raw = Path(path)
        if '..' in raw.parts:
            raise ValueError('configured input contains a parent component')
        inv.require(str(raw if raw.is_absolute() else origin / raw), h)
    adapter = inv.require(*cfg['standin_truth'], group='adapter')
    evidence_roots = tuple(canonical(r) for r in b['release_evidence_roots'])
    if not evidence_roots or any(not any(within(r, root) for root in inv.roots) or not disjoint(r, (adapter.parent,))
                                 for r in evidence_roots):
        raise ValueError('release evidence roots must exclude the adapter directory')
    evidence = [rec for rows in b['items'].values() for rec in rows]
    evidence.extend(b[k] for k in ('user_release_ruling', 'timestamp_record'))
    if any(not any(within(canonical(rec['path']), root) for root in evidence_roots) for rec in evidence):
        raise ValueError('release evidence outside reader credential roots')
    for path in b['configured_leaves']:
        inv.require(path)
    done = inv.require(*cfg['stage_a']['DONE_inputs_shared'], group='stage_a')
    data = json.loads(done.read_bytes())
    for name, h in data['artifacts'].items():
        rel = Path(name)
        if rel.is_absolute() or '..' in rel.parts:
            raise ValueError('shared-input artifact escapes its origin')
        inv.require(str(origin / rel), h)
    roots = [rec for rec in b['items']['cl308_root_seal'] if Path(rec['path']).name == 'CL308_ROOT_30.json']
    if len(roots) != 1:
        raise ValueError('one reviewed CL308 root required')
    root30 = json.loads(Path(roots[0]['path']).read_bytes())
    expected = {(s, m, i) for s in (20261006, 20261007, 20261008)
                for m, n in (('N1', 4), ('N1b', 4), ('N2', 2)) for i in range(n)}
    sets = root30['sets']
    if len(sets) != 30 or {(x['seed'], x['method'], x['a']) for x in sets} != expected:
        raise ValueError('CL308 root membership')
    release = {k: b[k] for k in ('mode', 'run_root', 'items', 'user_release_ruling',
                                  'timestamp_record', 'push_commit')}
    release.update(seed_order=[20261006, 20261007, 20261008], purpose='CL436-A',
                   label_free_roots=list(map(str, evidence_roots)),
                   a_binding_sha256=digest, environment_sha256=b['environment']['sha256'])
    with out.open('x', encoding='utf-8') as f:
        json.dump(release, f, sort_keys=True, indent=2)
    return {'release_sha256': sha(out), 'inventory_files': len(inv.leaves), 'cl308_sets': len(sets)}


if __name__ == '__main__':
    from womdr.release import REQUIRED_RELEASE_ITEMS

    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('binding', type=Path)
    p.add_argument('sha256')
    p.add_argument('output', type=Path)
    args = p.parse_args()
    print(json.dumps(build(args.binding, args.sha256, args.output, REQUIRED_RELEASE_ITEMS), sort_keys=True))
