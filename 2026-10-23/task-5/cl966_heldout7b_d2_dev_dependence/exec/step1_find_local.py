"""CL966 step 1 (local, read-only): what per-vehicle-day / per-window gain data exist under
T5\\cl231_policy_stage_real_run\\results\\ ?

Prints, for every file under results/ (the only directory walked): size and SHA-256;
for every CSV: the header line only (no data rows);
for every JSON / JSONL: the key paths whose last component mentions day / theta / window / _days
(key names only, no values printed), plus the number of JSONL lines.
Values are never printed by this script.
usage: python -I -B step1_find_local.py <results dir> <out file>
"""
import hashlib, json, os, sys

KEYWORDS = ('day', 'theta', 'window', 'per_')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def key_paths(obj, prefix=''):
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = prefix + '/' + str(k)
            out.append((p, type(v).__name__, len(v) if isinstance(v, (list, dict)) else None))
            out.extend(key_paths(v, p))
    elif isinstance(obj, list):
        for i, v in enumerate(obj[:1]):          # structure of the first element only
            out.extend(key_paths(v, prefix + '[0]'))
    return out


def main():
    root, outp = sys.argv[1], sys.argv[2]
    lines = ['root: %s' % os.path.abspath(root)]
    files = []
    for d, dn, fn in os.walk(root):
        dn.sort()
        for f in sorted(fn):
            files.append(os.path.join(d, f))
    lines.append('files: %d' % len(files))
    for p in files:
        rel = os.path.relpath(p, root).replace('\\', '/')
        lines.append('FILE %s size=%d sha256=%s' % (rel, os.path.getsize(p), sha(p)))
    for p in files:
        rel = os.path.relpath(p, root).replace('\\', '/')
        if p.endswith('.csv'):
            with open(p, encoding='utf-8') as f:
                hdr = f.readline().rstrip('\n')
                n = sum(1 for _ in f)
            lines.append('CSVHEADER %s rows=%d header=%s' % (rel, n, hdr))
        elif p.endswith('.json') or p.endswith('.jsonl'):
            with open(p, encoding='utf-8') as f:
                txt = f.read()
            objs = [json.loads(l) for l in txt.splitlines() if l.strip()] if p.endswith('.jsonl') else [json.loads(txt)]
            if p.endswith('.jsonl'):
                lines.append('JSONL %s lines=%d' % (rel, len(objs)))
            seen = set()
            for o in objs:
                for kp, t, n in key_paths(o):
                    last = kp.rsplit('/', 1)[-1].lower()
                    if any(k in last for k in KEYWORDS) and kp not in seen:
                        seen.add(kp)
                        lines.append('KEY %s %s type=%s len=%s' % (rel, kp, t, n))
    with open(outp, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    print('wrote %s (%d lines)' % (outp, len(lines)))


if __name__ == '__main__':
    main()
