"""CL999B supplement 02: prod/pb241_job_v2.sh from prod/pb241_job.sh (9de2e8ec) by exact-once edits.
usage: python -I -B make_job241_v2.py V1 V2
"""
import hashlib, os, sys

src, out = sys.argv[1:3]
raw = open(src, 'rb').read()
if hashlib.sha256(raw).hexdigest() != '9de2e8ec3457f566cc61f837e5f7fbe86ebd6d66f2475042ce2d865ddf927c06':
    print('STOP: v1 digest'); sys.exit(2)
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
t = raw.decode('utf-8')
ELIG_ENV = ('env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= \\\n'
            '      REGISTERED_ELIGIBILITY_SOURCE="$(base64 -w0 "$I/eligibility_v1_0_1.py")" REGISTERED_COUNTS_SOURCE="$(base64 -w0 "$I/registered_counts.py")" \\\n')
reps = [
    ("#!/bin/bash\n",
     "#!/bin/bash\n# v2 (CL999B supplement 02; supersedes pb241_job.sh 9de2e8ec): pull also takes run/receipt243.json,\n"
     "# run/list_recording_ids.json and run/coverage.out; stage mcheck after plan (item 6); elig runs the parameterised copy\n"
     "# protected_eligibility_param_v1.py with the 0.h5 digest of the two equal builds (item 1); stage receipt after elig writes\n"
     "# receipt/build_receipt_cl999b.json (item 8); controls P1, P2, N13-N16; PB_FORCE_REDO=<stage> (rehearsal hook) ignores\n"
     "# that stage's .done marker to show the partial-state stop.\n"),
    ("done_or_partial() { [ -e \"$1.done\" ] && {",
     "done_or_partial() { [ -e \"$1.done\" ] && [ \"${PB_FORCE_REDO:-}\" != \"$1\" ] && {"),
    ("{ echo \"PB_T=$T PB_REHEARSAL=$REH PB_SRC243=$SRC243 PB_MARGIN=$MARGIN\";",
     "MODE=$([ \"$REH\" = 1 ] && echo rehearsal || echo production)\n"
     "{ echo \"PB_T=$T PB_REHEARSAL=$REH PB_SRC243=$SRC243 PB_MARGIN=$MARGIN PB_FORCE_REDO=${PB_FORCE_REDO:-} PB_R1_REF=${PB_R1_REF:-}\";"),
    ("  for p in rows/rows.cbound.json run/scene_sums.txt run/identity_sha256.txt; do\n",
     "  for p in rows/rows.cbound.json run/scene_sums.txt run/identity_sha256.txt run/receipt243.json run/list_recording_ids.json run/coverage.out; do\n"),
    ("  stamp > plan.done\nfi\n",
     "  stamp > plan.done\nfi\n\n# ---- mcheck (supplement 02 item 6: the writer's input manifest against the checked list and the 243 scene sums)\n"
     "if done_or_partial mcheck mcheck.out; then\n"
     "  \"${CK[@]}\" \"$I/pb_manifest_check.py\" \"$I/plan/manifest.json\" \"$F/list_recording_ids.json\" \"$F/scene_sums.txt\" > mcheck.out 2>&1 || stopat mcheck\n"
     "  stamp > mcheck.done\nfi\n"),
    ("  ID=$(head -c 64 \"$F/identity_sha256.txt\")\n",
     "  ID=$(head -c 64 \"$F/identity_sha256.txt\")\n"
     "  H5A=$(sha256sum \"$T/h5/0.h5\" | cut -c1-64); H5B=$(sha256sum \"$T/h5_b/0.h5\" | cut -c1-64)\n"
     "  [ \"$H5A\" = \"$H5B\" ] || stopat \"elig: the two builds' 0.h5 differ\"\n"),
    ("      nice -n 19 \"$PY\" -B \"$I/protected_eligibility.py\" \"$I/anchor_grid_v1.json\" \"$F/rows.cbound.json\" \"$F/scene_sums.txt\" \"$S\" \\\n"
     "      \"$T/h5/0.h5\" - - \"$ID\" \"$T/safe/safe_keys.json\" ) > elig.out 2> elig.err\n",
     "      nice -n 19 \"$PY\" -B \"$I/protected_eligibility_param_v1.py\" \"$I/anchor_grid_v1.json\" \"$F/rows.cbound.json\" \"$F/scene_sums.txt\" \"$S\" \\\n"
     "      \"$T/h5/0.h5\" - - \"$ID\" \"$T/safe/safe_keys.json\" \"$H5A\" ) > elig.out 2> elig.err\n"),
    ("  stamp > elig.done\nfi\n",
     "  stamp > elig.done\nfi\n\n# ---- receipt (supplement 02 item 8: existing outputs and file digests only)\n"
     "if done_or_partial receipt \"$T/receipt\"; then\n"
     "  \"$PY\" -I -B \"$I/pb_build_receipt.py\" build \"$MODE\" \"$T\" \"$J\" \"$B/code/base_dataset_provenance_cl133.py\" \\\n"
     "    \"$T/receipt/build_receipt_cl999b.json\" > receipt.out 2>&1 || stopat receipt\n"
     "  \"$PY\" -I -B \"$I/pb_build_receipt.py\" check \"$T/receipt/build_receipt_cl999b.json\" > receipt_check.out 2>&1 || stopat \"receipt: check\"\n"
     "  stamp > receipt.done\nfi\n"),
    ("      \"$T/h5/0.h5\" - - \"$(printf '%064d' 0)\" \"$N/safe_wrong.json\" ) > \"$N/n11.out\" 2>&1; rc=$?\n",
     "      \"$T/h5/0.h5\" - - \"$(printf '%064d' 0)\" \"$N/safe_wrong.json\" \"$H5R\" ) > \"$N/n11.out\" 2>&1; rc=$?\n"),
    ("  : > controls.out\n",
     "  : > controls.out\n  H5R=$(sha256sum \"$T/h5/0.h5\" | cut -c1-64); ID=$(head -c 64 \"$F/identity_sha256.txt\")\n"),
    ("  ( cd \"$I\" && env -i HOME=\"$HOME\" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= \\\n"
     "      REGISTERED_ELIGIBILITY_SOURCE=\"$(base64 -w0 \"$I/eligibility_v1_0_1.py\")\" REGISTERED_COUNTS_SOURCE=\"$(base64 -w0 \"$I/registered_counts.py\")\" \\\n"
     "      nice -n 19 \"$PY\" -B \"$I/protected_eligibility.py\" \"$I/anchor_grid_v1.json\" \"$F/rows.cbound.json\" \"$F/scene_sums.txt\" \"$S\" \\\n"
     "      \"$T/h5/0.h5\" - - \"$(printf '%064d' 0)\"",
     "  ( cd \"$I\" && " + ELIG_ENV +
     "      nice -n 19 \"$PY\" -B \"$I/protected_eligibility_param_v1.py\" \"$I/anchor_grid_v1.json\" \"$F/rows.cbound.json\" \"$F/scene_sums.txt\" \"$S\" \\\n"
     "      \"$T/h5/0.h5\" - - \"$(printf '%064d' 0)\""),
    ("  echo \"controls PASS $(grep -c ', PASS$' controls.out) FAIL $(grep -c ', FAIL$' controls.out)\" >> controls.out\n",
     "  # supplement 02 item 1: the copy against the unchanged original (same H5, which equals 1033df33 in the rehearsal)\n"
     "  ( cd \"$I\" && " + ELIG_ENV +
     "      nice -n 19 \"$PY\" -B \"$I/protected_eligibility.py\" \"$I/anchor_grid_v1.json\" \"$F/rows.cbound.json\" \"$F/scene_sums.txt\" \"$S\" \\\n"
     "      \"$T/h5/0.h5\" - - \"$ID\" \"$N/orig_safe_keys.json\" ) > \"$N/orig.out\" 2> \"$N/orig.err\"; rc=$?\n"
     "  if [ $rc = 0 ] && cmp -s \"$N/orig_safe_keys.json\" \"$T/safe/safe_keys.json\" && [ \"$(head -1 \"$N/orig.out\")\" = \"$(head -1 elig.out)\" ]; then v=PASS; else v=FAIL; fi\n"
     "  echo \"CONTROL P1_elig_copy_equals_original: original rc $rc, projection and count line equal, $v\" >> controls.out\n"
     "  if [ -n \"${PB_R1_REF:-}\" ] && cmp -s \"$PB_R1_REF/safe/safe_keys.json\" \"$T/safe/safe_keys.json\" && [ \"$(head -1 \"$PB_R1_REF/run/elig.out\")\" = \"$(head -1 elig.out)\" ]; then v=PASS; else v=FAIL; fi\n"
     "  echo \"CONTROL P2_elig_copy_equals_first_rehearsal: projection and count line equal to the earlier rehearsal, $v\" >> controls.out\n"
     "  HX=$(\"$PY\" -I -B \"$I/pb_neg_fixtures241.py\" hexflip \"$H5R\")\n"
     "  ( cd \"$I\" && " + ELIG_ENV +
     "      nice -n 19 \"$PY\" -B \"$I/protected_eligibility_param_v1.py\" \"$I/anchor_grid_v1.json\" \"$F/rows.cbound.json\" \"$F/scene_sums.txt\" \"$S\" \\\n"
     "      \"$T/h5/0.h5\" - - \"$ID\" \"$N/safe_wrong_h5.json\" \"$HX\" ) > \"$N/n13.out\" 2>&1; rc=$?\n"
     "  if [ $rc != 0 ] && [ ! -e \"$N/safe_wrong_h5.json\" ]; then v=PASS; else v=FAIL; fi\n"
     "  echo \"CONTROL N13_elig_h5_param_one_hex_changed: rc $rc, projection written $([ -e \"$N/safe_wrong_h5.json\" ] && echo yes || echo no), wanted nonzero and no, $v\" >> controls.out\n"
     "  # supplement 02 item 6: manifest check must refuse a foreign recording and a changed scene digest\n"
     "  \"$PY\" -I -B \"$I/pb_neg_fixtures241.py\" manifest_rec \"$I/plan/manifest.json\" \"$N/manifest_rec.json\"\n"
     "  \"${CK[@]}\" \"$I/pb_manifest_check.py\" \"$N/manifest_rec.json\" \"$F/list_recording_ids.json\" \"$F/scene_sums.txt\" > \"$N/n14.out\" 2>&1; rc=$?\n"
     "  echo \"CONTROL N14_mcheck_foreign_recording: rc $rc, wanted nonzero, $([ $rc != 0 ] && echo PASS || echo FAIL)\" >> controls.out\n"
     "  \"$PY\" -I -B \"$I/pb_neg_fixtures241.py\" manifest_sha \"$I/plan/manifest.json\" \"$N/manifest_sha.json\"\n"
     "  \"${CK[@]}\" \"$I/pb_manifest_check.py\" \"$N/manifest_sha.json\" \"$F/list_recording_ids.json\" \"$F/scene_sums.txt\" > \"$N/n15.out\" 2>&1; rc=$?\n"
     "  echo \"CONTROL N15_mcheck_scene_digest_changed: rc $rc, wanted nonzero, $([ $rc != 0 ] && echo PASS || echo FAIL)\" >> controls.out\n"
     "  # supplement 02 item 8: the receipt check must refuse a receipt without one field\n"
     "  \"$PY\" -I -B \"$I/pb_neg_fixtures241.py\" receipt_drop \"$T/receipt/build_receipt_cl999b.json\" h5_sha256 \"$N/receipt_drop.json\"\n"
     "  \"$PY\" -I -B \"$I/pb_build_receipt.py\" check \"$N/receipt_drop.json\" > \"$N/n16.out\" 2>&1; rc=$?\n"
     "  echo \"CONTROL N16_receipt_missing_field: rc $rc, wanted nonzero, $([ $rc != 0 ] && echo PASS || echo FAIL)\" >> controls.out\n"
     "  echo \"controls PASS $(grep -c ', PASS$' controls.out) FAIL $(grep -c ', FAIL$' controls.out)\" >> controls.out\n"),
]
for o, n in reps:
    if t.count(o) != 1:
        print('STOP: not exactly once: %r' % o[:70]); sys.exit(2)
    t = t.replace(o, n)
with open(out, 'x', encoding='utf-8', newline='') as f:
    f.write(t)
print('%s  %s' % (hashlib.sha256(t.encode('utf-8')).hexdigest(), os.path.basename(out)))
