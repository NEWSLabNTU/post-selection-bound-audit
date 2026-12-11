#!/bin/bash
# Revision r2 of rehearse_s05_wsl.sh: runs s05_job_r2.sh instead of s05_job.sh (the only change).
# CL968 supplement 05 local rehearsal (WSL Ubuntu-22.04, same OS as 243). Stand-ins: synthetic zips/members/rows
# (no real recording, zip or scene), stand-in ledger modules and adapter (rehearse_s05_inputs/, marked STAND-IN);
# production_entry.py is the real entry rebuilt from records/r8_243_console.txt (sha256 550cc8e0..., checked here).
# usage: wsl -d Ubuntu-22.04 -- bash rehearse_s05_wsl.sh <tag>      sandbox /tmp/cl968_s05_reh_<tag> (must not exist)
# Cases: 1 job end-to-end (must pass: extract rc 0, P1 PASS, P2 PASS, convert rc 0, all SAME, P3 PASS, 0 refused)
#        2 P1 must-fail: one extra same-shard non-subset member extracted -> P1 FAIL
#        3 P2 must-fail: another entry copy (one comment line appended) -> P2 FAIL, rc 5, nothing converted
#        3b P2 must-fail (env field): --env-prefix not containing the interpreter -> P2 FAIL
#        4 P3 must-fail: comparer copy that calls every pair SAME -> P3 FAIL
#        5 mismatch reporting: one dev scene perturbed in one field -> DIFFERENT with that field path
#        6 write guard: the stand-in adapter writes outside the allowed root -> refused, file absent
set -u
S=/mnt/d/Codex/2026-10-23/task-5/cl968_heldout7b_cl965_supp01/exec_h5pre
X=$S/scripts; IN=$S/rehearse_s05_inputs
B=/tmp/cl968_s05_reh_${1:?tag}
[ -e "$B" ] && { echo "STOP: $B exists"; exit 2; }
mkdir -p "$B"; cd "$B" || exit 2
P=$B/p
mkdir -p "$P/code" "$P/zips" "$P/maps/nuplan-maps-v1.0/.maplocks" "$P/maps/nuplan-maps-v1.0/us-x/1" "$P/dev/scenarios" "$P/repos/ScenarioNet"
cp "$IN"/*.py "$P/code/"
echo '{}' > "$P/maps/nuplan-maps-v1.0/nuplan-maps-v1.0.json"; echo m > "$P/maps/nuplan-maps-v1.0/us-x/1/map.gpkg"
echo "== entry copy sha256 (expected 550cc8e0...)"; sha256sum "$P/code/production_entry.py"
python3 - "$P" "$B" <<'PY'
import hashlib, json, os, pickle, sys, zipfile
sys.path.insert(0, os.path.join(sys.argv[1], 'code'))
from pathlib import Path
import anchor_81_adapter as a
P, B = sys.argv[1], sys.argv[2]
recs = [(1, 'train_vegas_3', 1), (2, 'train_vegas_5', 1), (3, 'test', 2)]
members, extra, rows = [], [], []
n = 0
for k, shard, nf in recs:
    for j in range(nf):
        n += 1
        members.append((k, 'data/cache/%s/2000.01.%02d.00.00.00_veh-0_%05d_%05d.db' % (shard, k, j, j + 1)))
    extra.append((90 + k, 'data/cache/%s/2001.02.%02d.00.00.00_veh-9_%05d_%05d.db' % (shard, k, 7, 8)))
for i, (k, p) in enumerate(members):
    for t in range(2):
        tok = hashlib.sha256(('%s-%d' % (p, t)).encode()).hexdigest()[:16]
        rows.append({'recording_id': 'synthetic-rec-%d' % k, 'actual_anchor_timestamp_us': 1000 * i + t,
                     'actual_anchor_token': tok, 'start_token': tok, 'start_timestamp_us': 0, 'end_timestamp_us': 8000000,
                     'member_path': p, 'map_version': 'us-x', 'expected_timestamps_sha256': 'x', 'expected_tokens_sha256': 'x'})
zips = {}
for k, p in members + extra:
    zips.setdefault(p.split('/')[2], []).append(p)
for shard, ps in zips.items():
    with zipfile.ZipFile(os.path.join(P, 'zips', 'nuplan-v1.1_%s.zip' % shard), 'w', zipfile.ZIP_DEFLATED) as z:
        for p in ps:
            z.writestr(p, (p * 2000).encode())
open(os.path.join(B, 'members.txt'), 'w').write(''.join('%d %s\n' % m for m in members))
open(os.path.join(B, 'members_plus_extra.txt'), 'w').write(''.join('%d %s\n' % m for m in members + extra[:1]))
open(os.path.join(B, 'rows.json'), 'w').write(json.dumps({'source_list_sha256': 'synthetic', 'rows': rows}, indent=1, sort_keys=True) + '\n')
devdb = Path(B) / 'devdb'
for k, p in members:
    (devdb / p).parent.mkdir(parents=True, exist_ok=True); (devdb / p).write_bytes(b'x')
summ = {}
for r in rows:
    name, d = a.build_converted_anchor(r, devdb, Path(P) / 'maps' / 'nuplan-maps-v1.0')
    (Path(P) / 'dev' / 'scenarios' / name).write_bytes(pickle.dumps(d, protocol=pickle.HIGHEST_PROTOCOL))
    summ[name] = d['metadata']
(Path(P) / 'dev' / 'dataset_summary.pkl').write_bytes(pickle.dumps(summ, protocol=pickle.HIGHEST_PROTOCOL))
print('synthetic: members %d, extra %d, rows %d, zips %d, dev scenes %d' % (len(members), len(extra), len(rows), len(zips), len(summ)))
PY
ROWS_SHA=$(sha256sum "$B/rows.json" | cut -c1-64)
ENTRY=550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae
R=$B/r; mkdir -p "$R/inputs" "$R/run" "$R/dbroot"
cp "$X/s05_extract.py" "$X/s05_p1_check.py" "$X/s05_drive.py" "$X/s05_compare.py" "$R/inputs/"
cp "$B/members.txt" "$R/inputs/s05_members.txt"; cp "$B/rows.json" "$R/inputs/s05_rows.json"
export CL968_P=$P CL968_R=$R CL968_CP=/usr/bin/python3 CL968_ENVP=/usr CL968_T=$P/code CL968_M=$P/maps/nuplan-maps-v1.0 \
  CL968_D=$P/dev CL968_Z=$P/zips CL968_SNP=$P/repos/ScenarioNet CL968_ENTRY_SHA=$ENTRY CL968_ROWS_SHA=$ROWS_SHA

echo "== case 1: job end-to-end"
bash "$X/s05_job_r2.sh"; echo "job rc=$?"
for f in extract.rc p1.rc convert.rc compare.rc job_stopped_at.txt; do [ -f "$R/run/$f" ] && echo "$f: $(cat "$R/run/$f")"; done
echo "-- extract.out"; cat "$R/run/extract.out"; echo "-- p1.out"; cat "$R/run/p1.out"
echo "-- convert.stdout"; cat "$R/run/convert.stdout"; echo "-- convert.stderr (tail)"; tail -5 "$R/run/convert.stderr"
echo "-- compare.out"; cat "$R/run/compare.out"; echo "-- compare.err (tail)"; tail -3 "$R/run/compare.err"
echo "-- out tree"; (cd "$R/out" && find . -maxdepth 2 | sort | head -20)
echo "-- newer_after"; cat "$R/run/newer_after.txt"
echo "-- snap before/after identical: $(cmp -s "$R/run/snap_before.txt" "$R/run/snap_after.txt" && echo yes || echo no)"
echo "-- cmdline"; cat "$R/run/convert_cmdline.txt"; echo "-- params lines: $(wc -l < "$R/run/convert_params.txt")"
python3 -c "import json,sys; r=json.load(open(sys.argv[1])); print('drive report: status', r['status'], 'rows', r['rows_converted'], 'refused', len(r['refused_writes']), 'p2', r['p2']['entry_match'], r['p2']['executable_in_env'], 'stub', r['result'].get('ledger'))" "$R/run/drive_report.json"

echo "== case 2: P1 must-fail (one extra same-shard member)"
mkdir -p "$B/c2/dbroot"
python3 -I -B "$X/s05_extract.py" "$P/zips" "$B/members_plus_extra.txt" "$B/c2/dbroot"; echo "extract rc=$?"
python3 -I -B "$X/s05_p1_check.py" "$B/c2/dbroot" "$B/members.txt"

echo "== case 3: P2 must-fail (another entry copy)"
mkdir -p "$B/c3code" "$B/c3r/run"; cp "$P/code/"*.py "$B/c3code/"; echo '# altered copy' >> "$B/c3code/production_entry.py"
sha256sum "$B/c3code/production_entry.py"
python3 -B "$X/s05_drive.py" --code-dir "$B/c3code" --expect-entry-sha $ENTRY --env-prefix /usr --list "$B/rows.json" \
  --list-sha256 $ROWS_SHA --dbroot "$R/dbroot" --map-root "$P/maps/nuplan-maps-v1.0" --output "$B/c3r/out" \
  --runtime-root "$B/c3r/out/.runtime" --allowed-root "$B/c3r" --report "$B/c3r/run/drive_report.json"; echo "drive rc=$?"
echo "c3 out exists: $([ -e "$B/c3r/out" ] && echo yes || echo no)"
echo "== case 3b: P2 must-fail (interpreter outside env prefix)"
mkdir -p "$B/c3br/run"
python3 -B "$X/s05_drive.py" --code-dir "$P/code" --expect-entry-sha $ENTRY --env-prefix /opt/not-the-env --list "$B/rows.json" \
  --list-sha256 $ROWS_SHA --dbroot "$R/dbroot" --map-root "$P/maps/nuplan-maps-v1.0" --output "$B/c3br/out" \
  --runtime-root "$B/c3br/out/.runtime" --allowed-root "$B/c3br" --report "$B/c3br/run/drive_report.json"; echo "drive rc=$?"

echo "== case 4: P3 must-fail (comparer that calls every pair SAME)"
sed "s/^    sa, sb = sha(pa), sha(pb)$/    sa = sb = 'broken-standin'/" "$X/s05_compare.py" > "$B/compare_broken_standin.py"
echo "broken lines changed: $(diff "$X/s05_compare.py" "$B/compare_broken_standin.py" | grep -c '^>')"
python3 -I -B "$B/compare_broken_standin.py" --rows "$B/rows.json" --out "$R/out" --dev "$P/dev" --report "$B/c4_report.json" | grep -E 'P3|main'

echo "== case 5: mismatch reporting (one dev scene, one field perturbed)"
cp -r "$P/dev" "$B/c5dev"
python3 - "$B/c5dev/scenarios" <<'PY'
import os, pickle, sys
d = sys.argv[1]; n = sorted(os.listdir(d))[0]
s = pickle.load(open(os.path.join(d, n), 'rb')); s['tracks']['a1b2c3d4e5']['state']['heading'][5] += 0.25
open(os.path.join(d, n), 'wb').write(pickle.dumps(s, protocol=pickle.HIGHEST_PROTOCOL)); print('perturbed 1 leaf in 1 file')
PY
python3 -I -B "$X/s05_compare.py" --rows "$B/rows.json" --out "$R/out" --dev "$B/c5dev" --report "$B/c5_report.json"

echo "== case 6: write guard (stand-in adapter writes outside the allowed root)"
mkdir -p "$B/c6r/run"
CL968_STANDIN_ESCAPE="$B/outside_target.txt" python3 -B "$X/s05_drive.py" --code-dir "$P/code" --expect-entry-sha $ENTRY \
  --env-prefix /usr --list "$B/rows.json" --list-sha256 $ROWS_SHA --dbroot "$R/dbroot" --map-root "$P/maps/nuplan-maps-v1.0" \
  --output "$B/c6r/out" --runtime-root "$B/c6r/out/.runtime" --allowed-root "$B/c6r" --report "$B/c6r/run/drive_report.json" 2>&1 | tail -2
echo "outside file exists: $([ -e "$B/outside_target.txt" ] && echo yes || echo no)"
python3 -c "import json,sys; r=json.load(open(sys.argv[1])); print('c6 status', r['status'], 'refused', r['refused_writes'])" "$B/c6r/run/drive_report.json"
echo "== end"
