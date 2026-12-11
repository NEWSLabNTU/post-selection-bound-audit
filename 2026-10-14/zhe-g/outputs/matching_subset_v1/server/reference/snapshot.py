"""File list + size + mtime_ns snapshot of the existing directories/files this run reads (stat only, no content)."""
import os, sys, json, gzip
sys.dont_write_bytecode = True
ROOTS = ['/root/autodl-tmp/data_size_learning_curve_v1', '/root/autodl-tmp/column_list_v2', '/root/autodl-tmp/composition_meta_v1']
FILES = ['/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py',
         '/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/wf_dataset.py',
         '/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/diagnostics/extract.py',
         '/root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py',
         '/root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/wf_dataset.py',
         '/root/autodl-tmp/selector_selection_conditioned_v1/dev_acquisition.py',
         '/root/autodl-tmp/selector_selection_conditioned_v1/dev_vendor/cross_backbone/extract_wayformer.py']

def snap():
    out = {}
    for r in ROOTS:
        for d, dirs, files in os.walk(r):
            dirs.sort()
            for n in sorted(dirs) + sorted(files):
                p = os.path.join(d, n); s = os.lstat(p)
                out[p] = [s.st_size if not os.path.isdir(p) else -1, s.st_mtime_ns]
    for p in FILES:
        s = os.lstat(p); out[p] = [s.st_size, s.st_mtime_ns]
    return out

if __name__ == '__main__':
    mode, path = sys.argv[1], sys.argv[2]
    if mode == 'take':
        s = snap()
        with gzip.open(path, 'wt') as f:
            json.dump(s, f)
        print('SNAPSHOT', len(s))
    else:
        a = json.load(gzip.open(sys.argv[2], 'rt')); b = json.load(gzip.open(sys.argv[3], 'rt'))
        added = sorted(set(b) - set(a)); removed = sorted(set(a) - set(b)); changed = sorted(k for k in set(a) & set(b) if a[k] != b[k])
        res = dict(entries_before=len(a), entries_after=len(b), added=added, removed=removed, changed=changed,
                   result='IDENTICAL' if not (added or removed or changed) else 'DIFFERENT')
        print(json.dumps(res, indent=1))
