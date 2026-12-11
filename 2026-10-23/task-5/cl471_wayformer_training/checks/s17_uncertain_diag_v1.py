"""Diagnostic for the differing item of records/s17_uncertain_judge_1.txt: raw values only, from the pinned local copy of gate 2b's config.
How many entries each bound group has, and which paths occur in two groups.  It judges nothing and sends nothing."""
import collections
import json
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
p = H / 'records/s11_fixtures/home/thsxw/wf_train/configs/gate2b_s1_pin.json'
f = {k: v['value'] for k, v in json.loads(p.read_text(encoding='utf-8'))['fields'].items()}
lib, root = f['site_pth_bindings']['purelib'], f['unitraj_root']
groups = {'pth': [lib + '/' + k for k in f['site_pth_bindings']['files']], 'imports': [lib + '/' + k for k in f['bound_import_sha256']],
          'sources': [root + '/' + k for k in f['bound_source_sha256']], 'yaml': [f['upstream_config_yaml']['path'], f['method_yaml']['path']]}
seen = collections.Counter(x for g in groups.values() for x in g)
for name, items in groups.items():
    print('GROUP %s entries=%d' % (name, len(items)))
for x, n in sorted(seen.items()):
    if n > 1:
        print('IN_TWO_GROUPS %d %s' % (n, x))
print('ENTRIES %d DISTINCT_PATHS %d' % (sum(seen.values()), len(seen)))
