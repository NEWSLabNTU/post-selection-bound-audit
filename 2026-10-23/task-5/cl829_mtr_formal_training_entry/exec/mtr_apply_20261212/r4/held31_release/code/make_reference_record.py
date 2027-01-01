"""Binding table of the first-round final policies (H_cv, G_direct, P_del; three seeds) for first_round_refs.apply, from one finished policy run.
usage: python -B make_reference_record.py RUN_ROOT MANIFEST_SHA256 OUT_JSON(must not exist)      prints the digest of OUT_JSON
Every selection, weight and standardizer file is checked against the run's MANIFEST.json, and the digests inside the selections against it too."""
import json
import math
import sys
from pathlib import Path

from wfledger import storage as ST

SYSTEMS, POLICIES = (20261006, 20261007, 20261008), ('H_cv', 'G_direct', 'P_del')


def need(condition, why):
    if not condition:
        raise ValueError(why)


def build(root, manifest_sha, out):
    root = Path(root)
    manifest = ST.json_verified(root / 'MANIFEST.json', manifest_sha)
    systems = {}
    for s in SYSTEMS:
        systems[str(s)] = {}
        for p in POLICIES:
            stem = '%s_s%d' % (p, s)
            sel = 'selection/%s.json' % stem
            final = ST.json_verified(root / sel, manifest[sel]['sha256'])['final']
            tau, budget = float(final['chosen']['tau']), final['chosen']['T']
            need(not math.isnan(tau) and ((budget is None) if p == 'H_cv' else (type(budget) is int and budget > 0)), stem + ': threshold or budget')
            record = dict(tau=str(tau), budget=budget, selection_sha256=manifest[sel]['sha256'])
            if p != 'H_cv':
                record.update(final_seed=final['final_seed'], standardizer_sha256=final['standardizer_sha256'], files={})
                for kind in ('weights', 'standardizer'):
                    need(final[kind + '_file_sha256'] == manifest['final/%s_%s.bin' % (stem, kind)]['sha256'], stem + ': selection names another ' + kind)
                    for ext in ('bin', 'json'):
                        name = '%s_%s.%s' % (stem, kind, ext)
                        need(ST.file_sha(root / 'final' / name) == manifest['final/' + name]['sha256'], name + ' differs from the run manifest')
                        record['files'][name] = manifest['final/' + name]['sha256']
            systems[str(s)][p] = record
    ST.json_new(out, dict(schema='cl829-mtr-first-round-references-v1', run_manifest_sha256=manifest_sha, systems=systems))
    return ST.file_sha(out)


if __name__ == '__main__':
    print('REFERENCES', build(*sys.argv[1:4]))
