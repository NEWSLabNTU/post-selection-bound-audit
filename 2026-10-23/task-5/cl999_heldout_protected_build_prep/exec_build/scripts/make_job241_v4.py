"""CL999B supplement 04 item 2: prod/pb241_job_v4.sh from prod/pb241_job_v3.sh (99aad653) by exact-once edits:
the plan stage runs pb_make_plan_v2.py with --limit-bytes $PB_LIMIT_BYTES (required environment value, recorded in
params.txt); controls P3, P4, P5 and N17-N21 on the plan generator; information lines on the limit fields.
usage: python -I -B make_job241_v4.py V3 V4
"""
import hashlib, os, sys

src, out = sys.argv[1:3]
raw = open(src, 'rb').read()
if hashlib.sha256(raw).hexdigest() != '99aad65377026c901b50cdbea2e7ec1573099114d4698210bff3d39c0443d868':
    print('STOP: v3 digest'); sys.exit(2)
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
t = raw.decode('utf-8')
reps = [
    ("#!/bin/bash\n# v3 (CL999B supplement 03;",
     "#!/bin/bash\n# v4 (CL999B supplement 04; supersedes pb241_job_v3.sh 99aad653): the plan stage runs pb_make_plan_v2.py with\n"
     "# --limit-bytes $PB_LIMIT_BYTES (required; the writer's logical limit, H5 limit and reservation); controls P3 (v2 at\n"
     "# 40000000000 byte-equal to v1, manifest equal to the r3 manifest at PB_R3_REF), P4 (40e9 vs 80e9: plans differ in\n"
     "# limit_bytes only), P5 (the build plans carry PB_LIMIT_BYTES), N17-N21 (missing or non-positive-integer limit refused,\n"
     "# nothing written); INFO lines: limit fields of the writer receipt, plan keys that differ from the r3 plan.\n"
     "# v3 (CL999B supplement 03;"),
    ("#  plan   pb_make_plan.py: manifest.json, plan_a.json (h5/), plan_b.json (h5_b/)\n",
     "#  plan   pb_make_plan_v2.py --limit-bytes $PB_LIMIT_BYTES: manifest.json, plan_a.json (h5/), plan_b.json (h5_b/)\n"),
    ("MARGIN=${PB_MARGIN:-100000000000}\n",
     "MARGIN=${PB_MARGIN:-100000000000}\nLIMIT=${PB_LIMIT_BYTES:?}\n"),
    ('PB_FORCE_REDO=${PB_FORCE_REDO:-} PB_R1_REF=${PB_R1_REF:-}"; echo "job file sha256',
     'PB_FORCE_REDO=${PB_FORCE_REDO:-} PB_R1_REF=${PB_R1_REF:-} PB_R3_REF=${PB_R3_REF:-} PB_LIMIT_BYTES=$LIMIT"; echo "job file sha256'),
    ('  "${CK[@]}" "$I/pb_make_plan.py" "$F/rows.cbound.json" "$F/scene_sums.txt" "$I/plan_cl133_b1.json" "$PLAN_SHA133" "$T" "$I/plan" > plan.out 2>&1 || stopat plan\n',
     '  "${CK[@]}" "$I/pb_make_plan_v2.py" "$F/rows.cbound.json" "$F/scene_sums.txt" "$I/plan_cl133_b1.json" "$PLAN_SHA133" "$T" "$I/plan" \\\n'
     '    --limit-bytes "$LIMIT" > plan.out 2>&1 || stopat plan\n'),
    ('  echo "controls PASS $(grep -c \', PASS$\' controls.out) FAIL $(grep -c \', FAIL$\' controls.out)" >> controls.out\n',
     '  # supplement 04 item 2: the plan generator v2 and its --limit-bytes argument (same arguments and output path for every\n'
     '  # run, outputs moved aside between runs, so the embedded manifest path is the same)\n'
     '  P=$N/plan; mkdir -p "$P"\n'
     '  G=("$F/rows.cbound.json" "$F/scene_sums.txt" "$I/plan_cl133_b1.json" "$PLAN_SHA133" "$T")\n'
     '  "${CK[@]}" "$I/pb_make_plan.py" "${G[@]}" "$P/x" > "$P/v1.out" 2>&1 && mv "$P/x" "$P/x_v1"\n'
     '  "${CK[@]}" "$I/pb_make_plan_v2.py" "${G[@]}" "$P/x" --limit-bytes 40000000000 > "$P/v2_40.out" 2>&1 && mv "$P/x" "$P/x_40"\n'
     '  "${CK[@]}" "$I/pb_make_plan_v2.py" "${G[@]}" "$P/x" --limit-bytes 80000000000 > "$P/v2_80.out" 2>&1 && mv "$P/x" "$P/x_80"\n'
     '  ok=1; for f in manifest.json plan_a.json plan_b.json; do cmp -s "$P/x_v1/$f" "$P/x_40/$f" || ok=0; done\n'
     '  cmp -s "$P/x_40/manifest.json" "${PB_R3_REF:-/nonexistent}/inputs/plan/manifest.json" || ok=0\n'
     '  echo "CONTROL P3_plan_v2_40e9_equals_v1: manifest, plan_a, plan_b byte-equal to v1, manifest equal to r3, $([ $ok = 1 ] && echo PASS || echo FAIL)" >> controls.out\n'
     '  ok=1; cmp -s "$P/x_40/manifest.json" "$P/x_80/manifest.json" || ok=0\n'
     '  for t in a b; do "$PY" -I -B "$I/pb_plan_compare.py" keys "$P/x_40/plan_$t.json" "$P/x_80/plan_$t.json" limit_bytes >> "$P/p4.out" 2>&1 || ok=0; done\n'
     '  echo "CONTROL P4_plan_80e9_differs_in_limit_only: manifest equal, both plans differ in limit_bytes only, $([ $ok = 1 ] && echo PASS || echo FAIL)" >> controls.out\n'
     '  ok=1; for t in a b; do [ "$("$PY" -I -B "$I/pb_plan_compare.py" get "$I/plan/plan_$t.json" limit_bytes)" = "PLANCMP limit_bytes $LIMIT" ] || ok=0; done\n'
     '  echo "CONTROL P5_build_plans_carry_limit: plan_a and plan_b limit_bytes = $LIMIT, $([ $ok = 1 ] && echo PASS || echo FAIL)" >> controls.out\n'
     '  negp() { local name=$1; shift; "${CK[@]}" "$I/pb_make_plan_v2.py" "${G[@]}" "$P/$name" "$@" > "$P/$name.out" 2>&1; local rc=$?\n'
     '    if [ $rc != 0 ] && [ ! -e "$P/$name" ]; then v=PASS; else v=FAIL; fi\n'
     '    echo "CONTROL $name: rc $rc, output written $([ -e "$P/$name" ] && echo yes || echo no), wanted nonzero and no, $v" >> controls.out; }\n'
     '  negp N17_plan_limit_missing\n'
     '  negp N18_plan_limit_zero --limit-bytes 0\n'
     '  negp N19_plan_limit_exponent --limit-bytes 8e10\n'
     '  negp N20_plan_limit_negative --limit-bytes -80000000000\n'
     '  negp N21_plan_limit_no_value --limit-bytes\n'
     '  echo "INFO writer receipt limit fields: $(grep -o \'"[a-z_]*\\(limit\\|reserv\\)[a-z_]*": *[0-9]*\' "$T/h5/build_receipt.json" | tr \'\\n\' \' \')" >> controls.out\n'
     '  echo "INFO plan_a keys differing from r3: $("$PY" -I -B "$I/pb_plan_compare.py" keys "${PB_R3_REF:-/nonexistent}/inputs/plan/plan_a.json" "$I/plan/plan_a.json" - 2>&1)" >> controls.out\n'
     '  echo "controls PASS $(grep -c \', PASS$\' controls.out) FAIL $(grep -c \', FAIL$\' controls.out)" >> controls.out\n'),
]
for old, new in reps:
    if t.count(old) != 1:
        print('STOP: anchor count %d for %r' % (t.count(old), old[:70])); sys.exit(2)
    t = t.replace(old, new)
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('%s  %s' % (hashlib.sha256(open(out, 'rb').read()).hexdigest(), out))
