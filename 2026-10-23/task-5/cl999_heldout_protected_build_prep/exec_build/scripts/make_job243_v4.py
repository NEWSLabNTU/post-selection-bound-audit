"""CL999B supplement 03: prod/pb243_job_v4.sh from prod/pb243_job_v3.sh (849fa968) by exact-once edits:
overlap20 stage runs pb_overlap20_v2.py (levels 1 and 2 under the 12-05 directory, item 1); done_or_partial keeps the
stage name for its stop message (item 2); controls C7/C8 rewritten for the v2 output and C7b, C9, C10, C11 added.
usage: python -I -B make_job243_v4.py V3 V4
"""
import hashlib, os, sys

src, out = sys.argv[1:3]
raw = open(src, 'rb').read()
if hashlib.sha256(raw).hexdigest() != '849fa96824a19260218ad1cf11863bd1bc44dc12f1fbc9858f1ee0a2a156506c':
    print('STOP: v3 digest'); sys.exit(2)
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
t = raw.decode('utf-8')
OV = '"$1" -I -B "$2" "$3" "$4" | grep -q '
reps = [
    ("#!/bin/bash\n# v3 (CL999B supplement 02;",
     "#!/bin/bash\n# v4 (CL999B supplement 03; supersedes pb243_job_v3.sh 849fa968): overlap20 runs pb_overlap20_v2.py over the\n"
     "# directories on levels 1 and 2 under the 12-05 directory (the range of the 12-05 find -maxdepth 4), integers only;\n"
     "# done_or_partial names the stage in its stop message (it used the first output path); controls C7, C7b, C8-C11.\n"
     "# v3 (CL999B supplement 02;"),
    ("#  overlap20 pb_overlap20.py: entries of $OV20 (names only) equal to a recording_id of the list; integers only\n",
     "#  overlap20 pb_overlap20_v2.py: directories on levels 1-2 under $OV20 (names only, links not followed) against the\n"
     "#            list; integers only (printable by the 12-05 filter, distinct ids, overlaps)\n"),
    ('  local p; shift; for p in "$@"; do [ -e "$p" ] && stopat "partial_$1: $p exists without $1.done"; done; return 0; }\n',
     '  local s=$1 p; shift; for p in "$@"; do [ -e "$p" ] && stopat "partial_$s: $p exists without $s.done"; done; return 0; }\n'),
    ('  nice -n 19 "$CP" -I -B "$I/pb_overlap20.py" "$I/list.csv" "$OV20" > overlap20.out 2>&1\n',
     '  nice -n 19 "$CP" -I -B "$I/pb_overlap20_v2.py" "$I/list.csv" "$OV20" > overlap20.out 2>&1\n'),
    ('  ctl C7_overlap20_finds_one 0 bash -c \'' + OV + '"^OVERLAP20 entries 2; overlap 1;"\' _ "$CP" "$I/pb_overlap20.py" "$I/list.csv" "$N/ov20_one"\n'
     '  ctl C8_overlap20_finds_none 0 bash -c \'' + OV + '"^OVERLAP20 entries 1; overlap 0;"\' _ "$CP" "$I/pb_overlap20.py" "$I/list.csv" "$N/ov20_none"\n',
     '  # supplement 03: pb_overlap20_v2.py on synthetic trees (LR = a listed recording id; others are not recording ids)\n'
     '  LR=$(sed -n 2p "$I/list.csv" | cut -d, -f4)\n'
     '  [ "$(head -1 "$I/list.csv" | cut -d, -f4)" = recording_id ] && mkdir -p "$N/ov2_l2/a_dir/$LR" "$N/ov2_l2/not_a_recording" \\\n'
     '    "$N/ov2_deep/a/b/$LR" "$N/ov2_filt/x_split_x/$LR" "$N/ov2_link" && ln -s "$N/ov2_l2/a_dir" "$N/ov2_link/lnk"\n'
     '  ctl C7_overlap20_finds_one 0 bash -c \'' + OV + '"^OVERLAP20 entries 2; overlap 1; level 1 dirs 2; level 2 dirs 0;"\' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov20_one"\n'
     '  ctl C7b_overlap20_level2_finds_one 0 bash -c \'' + OV + '"^OVERLAP20 entries 3; overlap 1; level 1 dirs 2; level 2 dirs 1;"\' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov2_l2"\n'
     '  ctl C8_overlap20_finds_none 0 bash -c \'' + OV + '"^OVERLAP20 entries 1; overlap 0;"\' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov20_none"\n'
     '  ctl C9_overlap20_level3_not_counted 0 bash -c \'' + OV + '"^OVERLAP20 entries 2; overlap 0;"\' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov2_deep"\n'
     '  ctl C10_overlap20_hidden_path 0 bash -c \'' + OV + '"; overlap of those with the list 0; overlap of the not printable shaped entries with the list 1;"\' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov2_filt"\n'
     '  ctl C11_overlap20_link_not_followed 0 bash -c \'' + OV + '"^OVERLAP20 entries 0; overlap 0;"\' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov2_link"\n'),
]
for old, new in reps:
    if t.count(old) != 1:
        print('STOP: anchor count %d for %r' % (t.count(old), old[:70])); sys.exit(2)
    t = t.replace(old, new)
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('%s  %s' % (hashlib.sha256(open(out, 'rb').read()).hexdigest(), out))
