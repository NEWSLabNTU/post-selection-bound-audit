"""CL999B supplement 02: prod/pb243_job_v3.sh from prod/pb243_job_v2.sh (025c7a2e) by exact-once edits:
overlap20 stage after list (item 7), receipt243 stage after sums (items 6, 8), controls C6/C7/C8/N13 (items 3, 7).
usage: python -I -B make_job243_v3.py V2 V3
"""
import hashlib, os, sys

src, out = sys.argv[1:3]
raw = open(src, 'rb').read()
if hashlib.sha256(raw).hexdigest() != '025c7a2e8f8615cad0964dd7556932d98f18d4275ba4500a56e0bfb1102a48d2':
    print('STOP: v2 digest'); sys.exit(2)
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
t = raw.decode('utf-8')
reps = [
    ("#!/bin/bash\n# v2 (CL999B,",
     "#!/bin/bash\n# v3 (CL999B supplement 02; supersedes pb243_job_v2.sh 025c7a2e): stage overlap20 after list (item 7: entry names of\n"
     "# the 12-05 directory against the checked list, two integers only); stage receipt243 after sums (items 6 and 8: digests\n"
     "# and counts for the build receipt, list recording ids for the 241 manifest check); controls C6, C7, C8, N13. The list\n"
     "# now reaches 243 as ciphertext and is decrypted by the launcher (item 3); this job reads inputs/list.csv as before.\n"
     "# v2 (CL999B,"),
    ("#  allow     pb_allowlist_from_zips.py",
     "#  overlap20 pb_overlap20.py: entries of $OV20 (names only) equal to a recording_id of the list; integers only\n"
     "#  allow     pb_allowlist_from_zips.py"),
    ("#  delchk    cl965_delete_extracted.py",
     "#  receipt243 pb_receipt243.py: run/receipt243.json and run/list_recording_ids.json from existing outputs\n"
     "#  delchk    cl965_delete_extracted.py"),
    ("TB=$P/code/task_B_dev_manifest_2026-10-23_v3\n",
     "TB=$P/code/task_B_dev_manifest_2026-10-23_v3\nOV20=$P/data/cache/gate_s_pilot_v0_1/published\n"),
    ("  stamp > list.done\nfi\n",
     "  stamp > list.done\nfi\n\n# ---- overlap20 (names of the entries of one directory only; nothing under it is opened)\n"
     "if done_or_partial overlap20 overlap20.out; then\n"
     "  nice -n 19 \"$CP\" -I -B \"$I/pb_overlap20.py\" \"$I/list.csv\" \"$OV20\" > overlap20.out 2>&1\n"
     "  echo $? > overlap20.rc\n"
     "  grep -qx 'OVERLAP20 VERDICT: PASS' overlap20.out || stopat overlap20\n"
     "  stamp > overlap20.done\nfi\n"),
    ("  stamp > sums.done\nfi\n",
     "  stamp > sums.done\nfi\n\n# ---- receipt243 (digests and counts for the build receipt; list recording ids for the 241 manifest check)\n"
     "if done_or_partial receipt243 receipt243.json list_recording_ids.json; then\n"
     "  nice -n 19 \"$CP\" -I -B \"$I/pb_receipt243.py\" \"$I/list.csv\" overlap20.out \"$R/allow/extracted_paths.txt\" scene_sums.txt \\\n"
     "    identity_sha256.txt coverage.out \"$J\" > receipt243.out 2>&1\n"
     "  echo $? > receipt243.rc\n"
     "  grep -qx 'RECEIPT243 VERDICT: PASS' receipt243.out || stopat receipt243\n"
     "  stamp > receipt243.done\nfi\n"),
    ("  echo \"controls PASS $(grep -c ', PASS$' controls.out) FAIL $(grep -c ', FAIL$' controls.out)\" >> controls.out\n",
     "  # supplement 02: list ciphertext (item 3) and overlap20 counter (item 7)\n"
     "  ctl C6_list_decrypt_again 0 bash -c 'bash \"$1\" \"$2\" \"$3\" \"$4\" \"$5\" && \"$6\" -I -B \"$7\" \"$5\" \"$8\" \"$9\" \"${10}\"' _ \\\n"
     "    \"$I/pb_list_decrypt.sh\" \"$R/transfer/key.pem\" \"$I/listkey.enc\" \"$I/list.enc\" \"$N/list_again.csv\" \"$CP\" \"$I/pb_listcheck.py\" \\\n"
     "    \"$I/expected_list_sha256.txt\" \"$I/reference_header.csv\" \"$ROWS\"\n"
     "  cp \"$I/list.enc\" \"$N/list_flip.enc\"; X=$(od -An -tu1 -j 5 -N1 \"$N/list_flip.enc\" | tr -d ' ')\n"
     "  printf \"$(printf '\\\\%03o' $(( (X + 1) % 256 )))\" | dd of=\"$N/list_flip.enc\" bs=1 seek=5 conv=notrunc status=none\n"
     "  ctl N13_list_cipher_one_byte F bash -c 'bash \"$1\" \"$2\" \"$3\" \"$4\" \"$5\" && \"$6\" -I -B \"$7\" \"$5\" \"$8\" \"$9\" \"${10}\"' _ \\\n"
     "    \"$I/pb_list_decrypt.sh\" \"$R/transfer/key.pem\" \"$I/listkey.enc\" \"$N/list_flip.enc\" \"$N/list_flip.csv\" \"$CP\" \"$I/pb_listcheck.py\" \\\n"
     "    \"$I/expected_list_sha256.txt\" \"$I/reference_header.csv\" \"$ROWS\"\n"
     "  [ \"$(head -1 \"$I/list.csv\" | cut -d, -f4)\" = recording_id ] && mkdir -p \"$N/ov20_one/$(sed -n 2p \"$I/list.csv\" | cut -d, -f4)\" \"$N/ov20_one/not_a_recording\" \"$N/ov20_none/not_a_recording\"\n"
     "  ctl C7_overlap20_finds_one 0 bash -c '\"$1\" -I -B \"$2\" \"$3\" \"$4\" | grep -q \"^OVERLAP20 entries 2; overlap 1;\"' _ \"$CP\" \"$I/pb_overlap20.py\" \"$I/list.csv\" \"$N/ov20_one\"\n"
     "  ctl C8_overlap20_finds_none 0 bash -c '\"$1\" -I -B \"$2\" \"$3\" \"$4\" | grep -q \"^OVERLAP20 entries 1; overlap 0;\"' _ \"$CP\" \"$I/pb_overlap20.py\" \"$I/list.csv\" \"$N/ov20_none\"\n"
     "  echo \"controls PASS $(grep -c ', PASS$' controls.out) FAIL $(grep -c ', FAIL$' controls.out)\" >> controls.out\n"),
]
for o, n in reps:
    if t.count(o) != 1:
        print('STOP: not exactly once: %r' % o[:70]); sys.exit(2)
    t = t.replace(o, n)
with open(out, 'x', encoding='utf-8', newline='') as f:
    f.write(t)
print('%s  %s' % (hashlib.sha256(t.encode('utf-8')).hexdigest(), os.path.basename(out)))
