"""CL999B supplement 04 item 2: prod/pb_make_plan_v2.py from prod/pb_make_plan.py (330a5e3b) by exact-once edits:
a required --limit-bytes <positive integer> argument, checked before anything is read or written; the plans get
limit_bytes set to it (the only added change). usage: python -I -B make_plan_v2.py V1 V2
"""
import hashlib, os, sys

src, out = sys.argv[1:3]
raw = open(src, 'rb').read()
if hashlib.sha256(raw).hexdigest() != '330a5e3bf3e25555393f1242f89f66ce89e8380942f98e21521a74a58f5f3ca3':
    print('STOP: v1 digest'); sys.exit(2)
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
t = raw.decode('utf-8')
reps = [
    ('"""CL999B protected build, on 241:',
     '"""v2 (CL999B supplement 04 item 2; supersedes pb_make_plan.py 330a5e3b): required --limit-bytes <positive integer>,\n'
     'checked before anything is read or written; both plans get limit_bytes = that value (the writer uses it as its logical\n'
     'limit, H5 limit and reservation). With --limit-bytes 40000000000 (the CL133 plan value) the output equals v1.\n'
     'CL999B protected build, on 241:'),
    ('usage: python -I -B pb_make_plan.py ROWS_JSON SCENE_SUMS PLAN_CL133 PLAN_CL133_SHA ROOT OUTDIR\n',
     'usage: python -I -B pb_make_plan_v2.py ROWS_JSON SCENE_SUMS PLAN_CL133 PLAN_CL133_SHA ROOT OUTDIR --limit-bytes N\n'),
    ('scenario_root, scene_manifest, dataset_mapping changed.',
     'scenario_root, scene_manifest, dataset_mapping and limit_bytes set (limit_bytes differs only when N is not the plan value).'),
    ('rows_p, sums_p, plan_p, plan_sha, T, out = sys.argv[1:7]\n',
     "args = sys.argv[1:]\n"
     "if len(args) != 8 or args[6] != '--limit-bytes' or not re.fullmatch(r'[1-9][0-9]*', args[7]):\n"
     "    print('STOP: usage: pb_make_plan_v2.py ROWS_JSON SCENE_SUMS PLAN_CL133 PLAN_CL133_SHA ROOT OUTDIR --limit-bytes <positive integer>')\n"
     "    sys.exit(2)\n"
     "rows_p, sums_p, plan_p, plan_sha, T, out = args[:6]\n"
     "limit = int(args[7])\n"),
    ("                'scenario_root': T + '/scenes',\n",
     "                'scenario_root': T + '/scenes', 'limit_bytes': limit,\n"),
]
for old, new in reps:
    if t.count(old) != 1:
        print('STOP: anchor count %d for %r' % (t.count(old), old[:70])); sys.exit(2)
    t = t.replace(old, new)
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('%s  %s' % (hashlib.sha256(open(out, 'rb').read()).hexdigest(), out))
