#!/bin/bash
# CL968 supplement 06 local rehearsal (WSL Ubuntu-22.04, same OS as 243). Stand-ins only: synthetic zips/members/rows,
# a synthetic map tree and dev scene dir, stand-in ledger modules and adapter (rehearse_s06_inputs/, marked STAND-IN;
# the adapter holds a map file open 3 s and builds a dict whose key order follows the string hash seed);
# production_entry.py is the real entry rebuilt from records/r8_243_console.txt (sha256 550cc8e0..., printed here).
# usage: bash rehearse_s06_wsl.sh <tag>      sandbox /tmp/cl968_s06_reh_<tag> (must not exist)
# Base: a stand-in cl968_rehearsal as supplement 05 left it (inputs/, dbroot/ from s05_extract.py, out/ from a pass
# without a seed), copied into each case root.
# Cases: A synthetic r15 launcher, job end to end (must pass: P1-pre, S06-P3, COPY, two passes rc 0, S06-P1, S06-P2,
#          X1-MAP, X1-DEV; A vs B all SAME)
#        B S06-P1 must-fail: pass B without PYTHONHASHSEED -> S06-P1 FAIL (and A vs B bytes differ -> byte diagnostic runs)
#        C S06-P2 must-fail: pass B with --map-root = the shared map tree -> S06-P2 FAIL
#        D S06-P3 must-fail: one source directory time changed between two snapshots -> S06-P3 FAIL
#        E COPY must-fail: one byte of one copied file changed -> COPY FAIL
#        F the real r15_243_launch.sh against a stand-in root holding the real supplement 05 inputs: all digests ok,
#          launch; the job stops at p1pre (the stand-in dbroot lacks the real members; checks payload and launch path)
#        G rerun of A in the same root -> STOP exists, exit 4;  H one expected digest altered -> exit 5, no job.pid
set -u
S=/mnt/d/Codex/2026-10-23/task-5/cl968_heldout7b_cl965_supp01/exec_h5pre
X=$S/scripts; IN=$S/rehearse_s06_inputs
B=/tmp/cl968_s06_reh_${1:?tag}
[ -e "$B" ] && { echo "STOP: $B exists"; exit 2; }
mkdir -p "$B"; cd "$B" || exit 2
P=$B/p
M=$P/maps/extracted/nuplan-maps-v1.0
mkdir -p "$P/code" "$P/zips" "$M/.maplocks" "$M/us-x/1" "$M/us-y/2/sub" "$P/dev/scenarios" "$P/repos/ScenarioNet" "$P/envsrc/src"
cp "$IN"/*.py "$P/code/"
echo '{}' > "$M/nuplan-maps-v1.0.json"; echo m > "$M/us-x/1/map.gpkg"; head -c 300000 /dev/urandom > "$M/us-y/2/map.gpkg"
echo deep > "$M/us-y/2/sub/extra.bin"
echo "== entry copy sha256 (expected 550cc8e0...)"; sha256sum "$P/code/production_entry.py"
python3 - "$P" "$B" <<'PY'
import hashlib, json, os, pickle, sys, zipfile
sys.path.insert(0, os.path.join(sys.argv[1], 'code'))
from pathlib import Path
import anchor_81_adapter as a
a._HELD.append(None)  # builder: no 3 s hold
P, B = sys.argv[1], sys.argv[2]
recs = [(1, 'train_vegas_3', 1), (2, 'train_vegas_5', 1), (3, 'test', 2)]
members, rows = [], []
for k, shard, nf in recs:
    for j in range(nf):
        members.append((k, 'data/cache/%s/2000.01.%02d.00.00.00_veh-0_%05d_%05d.db' % (shard, k, j, j + 1)))
for i, (k, p) in enumerate(members):
    for t in range(2):
        tok = hashlib.sha256(('%s-%d' % (p, t)).encode()).hexdigest()[:16]
        rows.append({'recording_id': 'synthetic-rec-%d' % k, 'actual_anchor_timestamp_us': 1000 * i + t,
                     'actual_anchor_token': tok, 'start_token': tok, 'start_timestamp_us': 0, 'end_timestamp_us': 8000000,
                     'member_path': p, 'map_version': 'us-x', 'expected_timestamps_sha256': 'x', 'expected_tokens_sha256': 'x'})
zips = {}
for k, p in members:
    zips.setdefault(p.split('/')[2], []).append(p)
for shard, ps in zips.items():
    with zipfile.ZipFile(os.path.join(P, 'zips', 'nuplan-v1.1_%s.zip' % shard), 'w', zipfile.ZIP_DEFLATED) as z:
        for p in ps:
            z.writestr(p, (p * 2000).encode())
open(os.path.join(B, 'members.txt'), 'w').write(''.join('%d %s\n' % m for m in members))
open(os.path.join(B, 'rows.json'), 'w').write(json.dumps({'source_list_sha256': 'synthetic', 'rows': rows}, indent=1, sort_keys=True) + '\n')
devdb = Path(B) / 'devdb'
for k, p in members:
    (devdb / p).parent.mkdir(parents=True, exist_ok=True); (devdb / p).write_bytes(b'x')
summ = {}
for r in rows:
    name, d = a.build_converted_anchor(r, devdb, Path(P) / 'maps' / 'extracted' / 'nuplan-maps-v1.0')
    (Path(P) / 'dev' / 'scenarios' / name).write_bytes(pickle.dumps(d, protocol=pickle.HIGHEST_PROTOCOL))
    summ[name] = d['metadata']
(Path(P) / 'dev' / 'dataset_summary.pkl').write_bytes(pickle.dumps(summ, protocol=pickle.HIGHEST_PROTOCOL))
print('synthetic: members %d, rows %d, zips %d, dev scenes %d' % (len(members), len(rows), len(zips), len(summ)))
PY
ROWS_SHA=$(sha256sum "$B/rows.json" | cut -c1-64)
ENTRY=550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae
export CL968_CP=/usr/bin/python3 CL968_ENVP=/usr CL968_T=$P/code CL968_M=$M CL968_D=$P/dev CL968_Z=$P/zips \
  CL968_SNP=$P/repos/ScenarioNet CL968_ENTRY_SHA=$ENTRY CL968_ROWS_SHA=$ROWS_SHA

echo "== base: stand-in cl968_rehearsal as supplement 05 left it"
BR=$B/base/cl968_rehearsal; mkdir -p "$BR/inputs" "$BR/run" "$BR/dbroot"
cp "$X/s05_extract.py" "$X/s05_p1_check.py" "$X/s05_drive.py" "$X/s05_compare.py" "$BR/inputs/"
cp "$B/members.txt" "$BR/inputs/s05_members.txt"; cp "$B/rows.json" "$BR/inputs/s05_rows.json"
python3 -I -B "$X/s05_extract.py" "$P/zips" "$BR/inputs/s05_members.txt" "$BR/dbroot" | tail -1
python3 -B "$X/s05_drive.py" --code-dir "$P/code" --expect-entry-sha $ENTRY --env-prefix /usr --list "$BR/inputs/s05_rows.json" \
  --list-sha256 $ROWS_SHA --dbroot "$BR/dbroot" --map-root "$M" --output "$BR/out" --runtime-root "$BR/out/.runtime" \
  --allowed-root "$BR" --report "$BR/run/drive_report.json" | tail -3
(cd "$BR/inputs" && sha256sum s05_drive.py s05_compare.py s05_p1_check.py s05_members.txt s05_rows.json | sed -E 's/ [ *]/ inputs\//') > "$B/fixed_syn.txt"
cat "$B/fixed_syn.txt"
NEW=("$X/s06_job.sh" "$X/s06_treesnap.py" "$X/s06_treecmp.py" "$X/s06_pcheck.py" "$X/s05_bytediag.py")
python3 -I -B "$X/make_r15_script.py" "$X/r15_243_launch.sh.in" "$B/r15_synthetic.sh" "$B/fixed_syn.txt" "${NEW[@]}"

report() {  # $1 = case root
  local J=$1/cl968_rehearsal/run06
  for i in $(seq 1 90); do [ -f "$J/job_end.txt" ] && break; sleep 2; done
  echo "job_end present: $([ -f "$J/job_end.txt" ] && echo yes || echo no)"
  for f in overrides.txt job_stopped_at.txt p1pre.rc copy.rc convert_a.rc convert_b.rc pcheck.rc compare_AB.rc compare_AD.rc compare_A5.rc bytediag_AB.rc; do
    [ -f "$J/$f" ] && echo "$f: $(cat "$J/$f")"; done
  grep -h 'VERDICT\|CHANGED ENTRIES\|^S06\|^COPY\|^X1\|^pass \|^snapshot' "$J"/p1pre.out "$J"/snap_*.out "$J"/p3.out "$J"/copycheck.out \
    "$J"/x1_*.out "$J"/copy_after.out "$J"/pcheck.out 2>/dev/null
  for c in AB AD A5; do [ -f "$J/compare_$c.out" ] && echo "compare $c: $(grep '^main comparison' "$J/compare_$c.out")"; done
  [ -f "$J/bytediag_AB.out" ] && { echo "-- bytediag_AB (tail)"; tail -8 "$J/bytediag_AB.out"; }
  for p in a b; do [ -f "$J/cap_$p/fdseen.txt" ] && echo "fdseen $p: $(wc -l < "$J/cap_$p/fdseen.txt") ($(head -1 "$J/cap_$p/fdseen.txt"))"; done
  grep -h 'refused writes' "$J"/convert_*.stdout 2>/dev/null
  echo "-- newer_after counts"; grep '^-- newer' "$J/newer_after.txt" 2>/dev/null
}
newcase() {  # $1 = case root: copy of the base plus inputs06/run06 with the new files (direct job runs)
  mkdir -p "$1"; cp -a "$B/base/cl968_rehearsal" "$1/"
  mkdir -p "$1/cl968_rehearsal/inputs06" "$1/cl968_rehearsal/run06"; cp "${NEW[@]}" "$1/cl968_rehearsal/inputs06/"
}

echo "== case A: synthetic r15 launcher, job end to end"
mkdir -p "$B/A"; cp -a "$B/base/cl968_rehearsal" "$B/A/"
CL968_DF_OVERRIDE=/tmp CL968_P_OVERRIDE=$B/A CL968_P=$B/A bash "$B/r15_synthetic.sh" | grep -v '^   \[filter' | tail -40; echo "r15 rc=${PIPESTATUS[0]}"
report "$B/A"
echo "-- case A cmdline a"; cat "$B/A/cl968_rehearsal/run06/convert_cmdline_a.txt"
echo "-- case A params lines: $(wc -l < "$B/A/cl968_rehearsal/run06/convert_params.txt")"

echo "== case B: S06-P1 must-fail (pass B without PYTHONHASHSEED)"
newcase "$B/Bc"
(cd "$B/Bc/cl968_rehearsal/run06" && CL968_P=$B/Bc CL968_REH_SEED_B=UNSET bash "$B/Bc/cl968_rehearsal/inputs06/s06_job.sh"); echo "job rc=$?"
report "$B/Bc"

echo "== case C: S06-P2 must-fail (pass B --map-root = shared map tree)"
newcase "$B/Cc"
(cd "$B/Cc/cl968_rehearsal/run06" && CL968_P=$B/Cc CL968_REH_MAPROOT_B=$M bash "$B/Cc/cl968_rehearsal/inputs06/s06_job.sh"); echo "job rc=$?"
report "$B/Cc"

echo "== case D: S06-P3 must-fail (one source directory time changed between snapshots)"
cp -a "$M" "$B/Dsrc"
python3 -I -B "$X/s06_treesnap.py" "$B/Dsrc" "$B/D0.txt" --sha
touch -d '2001-01-01 00:00:00' "$B/Dsrc/us-y/2"
python3 -I -B "$X/s06_treesnap.py" "$B/Dsrc" "$B/D1.txt" --sha
python3 -I -B "$X/s06_treecmp.py" same S06-P3 "$B/D0.txt" "$B/D1.txt"
echo "-- same pair unchanged (must pass)"; python3 -I -B "$X/s06_treecmp.py" same S06-P3 "$B/D0.txt" "$B/D0.txt" | tail -1

echo "== case E: COPY must-fail (one byte of one copied file changed)"
cp -a "$M" "$B/Ecopy"
printf 'X' | dd of="$B/Ecopy/us-y/2/map.gpkg" bs=1 seek=1000 conv=notrunc status=none
python3 -I -B "$X/s06_treesnap.py" "$M" "$B/E_src.txt" --sha
python3 -I -B "$X/s06_treesnap.py" "$B/Ecopy" "$B/E_copy.txt" --sha
python3 -I -B "$X/s06_treecmp.py" copy COPY "$B/E_src.txt" "$B/E_copy.txt"

echo "== case F: real r15_243_launch.sh against a stand-in root with the real supplement 05 inputs"
mkdir -p "$B/F/cl968_rehearsal/inputs" "$B/F/cl968_rehearsal/dbroot"
cp "$X/s05_drive.py" "$X/s05_compare.py" "$X/s05_p1_check.py" "$X/s05_members.txt" "$X/s05_rows.json" "$B/F/cl968_rehearsal/inputs/"
CL968_DF_OVERRIDE=/tmp CL968_P_OVERRIDE=$B/F CL968_P=$B/F bash "$X/r15_243_launch.sh" > "$B/F_console.txt" 2>&1; echo "r15 rc=$?"
echo "digest lines ok: $(grep -c '^ok ' "$B/F_console.txt"); BAD: $(grep -c '^BAD ' "$B/F_console.txt")"
grep -h 'job pid\|STOP' "$B/F_console.txt"
for i in $(seq 1 30); do [ -f "$B/F/cl968_rehearsal/run06/job_end.txt" ] && break; sleep 2; done
echo "case F stopped at: $(cat "$B/F/cl968_rehearsal/run06/job_stopped_at.txt" 2>/dev/null)"

echo "== case G: rerun of A in the same root"
CL968_DF_OVERRIDE=/tmp CL968_P_OVERRIDE=$B/A CL968_P=$B/A bash "$B/r15_synthetic.sh" | tail -2; echo "r15 rc=${PIPESTATUS[0]}"
echo "== case H: one expected digest altered"
awk 'BEGIN{d=0} /^SUMS$/{s=0} s && /s06_job.sh$/ && !d {sub(/^./, ($0 ~ /^0/ ? "1" : "0")); d=1} /<<.SUMS.$/{s=1} {print}' "$B/r15_synthetic.sh" > "$B/r15_tampered.sh"
echo "lines changed: $(diff "$B/r15_synthetic.sh" "$B/r15_tampered.sh" | grep -c '^>')"
mkdir -p "$B/H"; cp -a "$B/base/cl968_rehearsal" "$B/H/"
CL968_DF_OVERRIDE=/tmp CL968_P_OVERRIDE=$B/H CL968_P=$B/H bash "$B/r15_tampered.sh" | tail -3; echo "r15 rc=${PIPESTATUS[0]}"
echo "job.pid present in H: $([ -e "$B/H/cl968_rehearsal/run06/job.pid" ] && echo yes || echo no)"
echo "== end"
