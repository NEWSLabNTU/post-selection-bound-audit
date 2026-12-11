"""CL999B supplement 01 item 1: make the two parameterised copies from the verified originals.
Each replacement must match exactly once in the original; the copy is written new (refuses to overwrite).
usage: python -I -B apply_copy_edits.py <exec_build dir>
Only the hard-coded split name (two places), the recording count 146 and the row count 2915 become parameters;
nothing else changes.
"""
import hashlib, os, sys

E = sys.argv[1]
JOBS = {
    ('enumerate_dev_anchors.py', '6d014c7f71e6dfd1e3a1018e75572f948fa1238fcfb6952e59777e45e43596d2',
     'enumerate_anchors_param_v1.py'): [
        ('    ap.add_argument("--config", type=pathlib.Path, required=True)\n    args = ap.parse_args()\n',
         '    ap.add_argument("--config", type=pathlib.Path, required=True)\n'
         '    ap.add_argument("--split", required=True)\n'
         '    ap.add_argument("--expected-recordings", type=int, required=True)\n    args = ap.parse_args()\n'),
        ('    allow = [r for r in all_allow if r["split"] == "development_v2_full"]\n',
         '    allow = [r for r in all_allow if r["split"] == args.split]\n'),
        ('    if len(dev_ids) != 146:\n        raise RuntimeError(f"expected 146 development recordings, found {len(dev_ids)}")\n',
         '    if len(dev_ids) != args.expected_recordings:\n'
         '        raise RuntimeError(f"expected {args.expected_recordings} development recordings, found {len(dev_ids)}")\n'),
        ('                "split": "development_v2_full",\n', '                "split": args.split,\n'),
    ],
    ('build_c_bound_lists.py', 'fff924f2fa820c8c35582a92c657e117501c6fe69f4243649fbcae9f5dffa943',
     'build_c_bound_lists_param_v1.py'): [
        ('    p.add_argument("--smoke-count", type=int, default=16)\n    args = p.parse_args()\n',
         '    p.add_argument("--smoke-count", type=int, default=16)\n'
         '    p.add_argument("--expected-rows", type=int, required=True)\n    args = p.parse_args()\n'),
        ('    if len(source) != 2915 or len(set(identities)) != len(source):\n',
         '    if len(source) != args.expected_rows or len(set(identities)) != len(source):\n'),
    ],
}
os.makedirs(os.path.join(E, 'prod'), exist_ok=True)
for (src, want, dst), edits in JOBS.items():
    raw = open(os.path.join(E, 'originals', src), 'rb').read()
    got = hashlib.sha256(raw).hexdigest()
    if got != want:
        print('STOP: %s sha %s' % (src, got)); sys.exit(2)
    text = raw.decode('utf-8')
    for old, new in edits:
        n = text.count(old)
        if n != 1:
            print('STOP: %s: a replacement matched %d times' % (src, n)); sys.exit(2)
        text = text.replace(old, new)
    out = os.path.join(E, 'prod', dst)
    if os.path.lexists(out):
        os.remove(out) if open(out, 'rb').read() == raw else None
    if os.path.lexists(out):
        print('STOP: %s exists and is not the plain copy' % dst); sys.exit(2)
    with open(out, 'xb') as f:
        f.write(text.encode('utf-8'))
    print('%s -> %s: %d replacements, sha %s' % (src, dst, len(edits), hashlib.sha256(text.encode('utf-8')).hexdigest()))
