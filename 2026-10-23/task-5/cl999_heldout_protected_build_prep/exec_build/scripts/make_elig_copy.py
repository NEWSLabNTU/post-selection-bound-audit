"""CL999B supplement 02 item 1: copy CL965 protected_eligibility.py (ecf79acd) to prod/protected_eligibility_param_v1.py
with the expected H5 digest taken from a required command-line argument (line 73) and its error text (line 75); the
argument reaches line 73 through run()'s signature (line 66) and the argv unpacking (lines 143-144). Line numbers stay.
Each replacement must match exactly once. Refuses an existing output.
usage: python -I -B make_elig_copy.py ORIGINAL OUT
"""
import hashlib, os, sys

src, out = sys.argv[1:3]
raw = open(src, 'rb').read()
if hashlib.sha256(raw).hexdigest() != 'ecf79acd8b19a201a417cc59d4c33a97ff8d441f27e4eac84aee097ecd64424e':
    print('STOP: original digest'); sys.exit(2)
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
t = raw.decode('utf-8')
reps = [
    ("def run(grid_path, source_rows, scene_sums, scene_root, h5_path, eligibility_path, counts_path, expected_identity_sha, output):\n",
     "def run(grid_path, source_rows, scene_sums, scene_root, h5_path, eligibility_path, counts_path, expected_identity_sha, output, expected_h5_sha):\n"),
    ("    expected_h5_sha = '1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19'\n",
     "    # expected_h5_sha: required last command-line argument (CL999B supplement 02 item 1; was a fixed rehearsal digest)\n"),
    ("        raise ValueError('rehearsal H5 digest differs from CL968 repeat receipt')\n",
     "        raise ValueError('H5 digest differs from the expected digest given on the command line')\n"),
    ("    grid, rows, sums, scenes, h5, eligibility, counts, expected, out = sys.argv[1:]\n",
     "    grid, rows, sums, scenes, h5, eligibility, counts, expected, out, expected_h5 = sys.argv[1:]\n"),
    ("    raise SystemExit(run(*(Path(x) for x in (grid, rows, sums, scenes, h5, eligibility, counts)), expected, Path(out)))\n",
     "    raise SystemExit(run(*(Path(x) for x in (grid, rows, sums, scenes, h5, eligibility, counts)), expected, Path(out), expected_h5))\n"),
]
for o, n in reps:
    if t.count(o) != 1:
        print('STOP: not exactly once: %r' % o[:60]); sys.exit(2)
    t = t.replace(o, n)
if t.count('\n') != raw.decode('utf-8').count('\n'):
    print('STOP: line count changed'); sys.exit(2)
with open(out, 'x', encoding='utf-8', newline='') as f:
    f.write(t)
print('original %s' % hashlib.sha256(raw).hexdigest())
print('copy     %s  %s' % (hashlib.sha256(t.encode('utf-8')).hexdigest(), os.path.basename(out)))
