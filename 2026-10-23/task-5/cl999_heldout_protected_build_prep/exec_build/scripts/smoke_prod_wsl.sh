#!/bin/bash
# CL999B local WSL smoke (synthetic data only, nothing sent): syntax of the shell files, compile of the Python files,
# pb_allowlist_from_zips.py on a synthetic package (pass, db_shards mismatch, missing recording), pb_listcheck.py
# fail cases, pb_rows_compare.py same / different. Kept under mktemp.
set -u
exec 2>&1
E=/mnt/d/Codex/2026-10-23/task-5/cl999_heldout_protected_build_prep/exec_build
T=$(mktemp -d /tmp/cl999_smoke_XXXXXX); echo "== smoke dir $T"
for f in "$E"/prod/*.sh; do bash -n "$f" && echo "bash -n ok ${f##*/}" || echo "bash -n FAIL ${f##*/}"; done
for f in "$E"/prod/*.py; do python3 -c 'import sys, ast; ast.parse(open(sys.argv[1]).read())' "$f" && echo "parse ok ${f##*/}" || echo "parse FAIL ${f##*/}"; done
mkdir -p "$T/z"
python3 - "$T/z" <<'PY'
import sys, zipfile
z = sys.argv[1]
with zipfile.ZipFile(z + '/nuplan-v1.1_arcA.zip', 'w') as f:
    for n in ['data/cache/arcA/2000.01.01.00.00.00_veh-1_00001_00002.db', 'data/cache/arcA/2000.01.01.00.00.00_veh-1_00003_00004.db',
              'data/cache/arcA/2000.01.01.00.00.00_veh-10_00001_00002.db', 'data/cache/arcA/2000.01.01.00.00.00_veh-1_x.db',
              'data/cache/other/2000.01.01.00.00.00_veh-1_00005_00006.db']:
        f.writestr(n, b'x')
PY
H='split,vehicle_day,vehicle_day_legacy,recording_id,archive,city,city_status,selection_sha256,db_shards,compressed_member_bytes,uncompressed_db_bytes'
printf '%s\n%s\n' "$H" 's1,d,d,2000.01.01.00.00.00_veh-1,arcA,c,s,x,2,1,1' > "$T/l_ok.csv"
printf '%s\n%s\n' "$H" 's1,d,d,2000.01.01.00.00.00_veh-1,arcA,c,s,x,3,1,1' > "$T/l_bad.csv"
printf '%s\n%s\n' "$H" 's1,d,d,2000.01.01.00.00.00_veh-2,arcA,c,s,x,1,1,1' > "$T/l_miss.csv"
python3 -I -B "$E/prod/pb_allowlist_from_zips.py" "$T/l_ok.csv" "$T/z" /x/dbroot "$T/a_ok"; echo "allow ok rc $? (want 0)"
cat "$T/a_ok/members.txt" | sed -E 's/[0-9]{4}(\.[0-9]{2}){5}_veh-[0-9]+/<REC>/g'; cat "$T/a_ok/recordings.json" | sed -E 's/[0-9]{4}(\.[0-9]{2}){5}_veh-[0-9]+/<REC>/g'; echo
python3 -I -B "$E/prod/pb_allowlist_from_zips.py" "$T/l_bad.csv" "$T/z" /x/dbroot "$T/a_bad"; echo "allow db_shards rc $? (want 2); out written: $([ -e "$T/a_bad" ] && echo yes || echo no)"
python3 -I -B "$E/prod/pb_allowlist_from_zips.py" "$T/l_miss.csv" "$T/z" /x/dbroot "$T/a_miss"; echo "allow missing rc $? (want 2)"
head -1 "$T/l_ok.csv" > "$T/ref.csv"; sha256sum "$T/l_ok.csv" | cut -c1-64 > "$T/sha.txt"
python3 -I -B "$E/prod/pb_listcheck.py" "$T/l_ok.csv" "$T/sha.txt" "$T/ref.csv" 1; echo "listcheck ok rc $? (want 0)"
python3 -I -B "$E/prod/pb_listcheck.py" "$T/l_bad.csv" "$T/sha.txt" "$T/ref.csv" 1; echo "listcheck digest rc $? (want 2)"
python3 -I -B "$E/prod/pb_listcheck.py" "$T/l_ok.csv" "$T/sha.txt" "$T/ref.csv" 2; echo "listcheck rows rc $? (want 2)"
printf 'x\n' > "$T/ref2.csv"
python3 -I -B "$E/prod/pb_listcheck.py" "$T/l_ok.csv" "$T/sha.txt" "$T/ref2.csv" 1; echo "listcheck header rc $? (want 2)"
echo '{"rows":[{"a":1},{"a":2}]}' > "$T/r1.json"; echo '{"rows":[{"a":1},{"a":3}]}' > "$T/r2.json"
python3 -I -B "$E/prod/pb_rows_compare.py" cbound "$T/r1.json" "$T/r1.json"; echo "cbound same rc $? (want 0)"
python3 -I -B "$E/prod/pb_rows_compare.py" cbound "$T/r1.json" "$T/r2.json"; echo "cbound diff rc $? (want 1)"
echo "== end; smoke dir kept at $T"
