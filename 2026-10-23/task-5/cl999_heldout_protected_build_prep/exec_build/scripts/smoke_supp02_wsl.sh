#!/bin/bash
# CL999B supplement 02 local smoke (own tooling; stand-in data and the 3-row development list only; nothing sent).
# usage: wsl bash smoke_supp02_wsl.sh keygen S        make a stand-in RSA key pair in S/k (plays the 243 side)
#        wsl bash smoke_supp02_wsl.sh check S         after the PC side encrypted the dev list into S/enc:
#   decrypt and compare; the supplement-02 control lines cut verbatim from prod/pb243_job_v3.sh run with stand-ins;
#   pb_overlap20.py, pb_receipt243.py, pb_manifest_check.py (+ fixtures), pb_build_receipt.py build/check (+ fixture)
#   on synthetic files (h5py stubbed: the builder only reads its version string).
set -u
exec 2>&1
E=/mnt/d/Codex/2026-10-23/task-5/cl999_heldout_protected_build_prep/exec_build
P=$E/prod
S=$2
echo "== openssl $(openssl version)"
if [ "$1" = keygen ]; then
  mkdir -p "$S/k"
  ( umask 077; openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out "$S/k/key.pem" 2>/dev/null )
  openssl pkey -in "$S/k/key.pem" -pubout -out "$S/k/pub.pem"
  echo "pub sha256 $(sha256sum "$S/k/pub.pem" | cut -c1-64)"
  exit 0
fi
L=$E/rehearsal_inputs/list_dev3.csv
echo "== 1 decrypt the PC-side ciphertext"
bash "$P/pb_list_decrypt.sh" "$S/k/key.pem" "$S/enc/listkey.enc" "$S/enc/list.enc" "$S/dec.csv"; echo "rc $?"
cmp "$S/dec.csv" "$L" && echo "decrypted list equals the plaintext: yes" || echo "decrypted list equals the plaintext: NO"
bash "$P/pb_list_decrypt.sh" "$S/k/key.pem" "$S/enc/listkey.enc" "$S/enc/list.enc" "$S/dec.csv"; echo "existing output rc $? (want 2)"
echo "== 2 supplement-02 control lines of pb243_job_v3.sh, verbatim, with stand-ins"
R=$S/R; I=$R/inputs; N=$R/neg; J=$R/run; ROWS=3; CP=python3
mkdir -p "$I" "$N" "$J" "$R/transfer"
cp "$S/k/key.pem" "$R/transfer/key.pem"; cp "$S/enc/list.enc" "$S/enc/listkey.enc" "$P/pb_list_decrypt.sh" "$P/pb_listcheck.py" "$P/pb_overlap20.py" "$I/"
cp "$L" "$I/list.csv"; cp "$E/rehearsal_inputs/expected_list_sha256_dev3.txt" "$I/expected_list_sha256.txt"; cp "$E/rehearsal_inputs/reference_header.csv" "$I/reference_header.csv"
C=$R/controls; mkdir -p "$C"; : > "$J/controls.out"; cd "$J"
ctl() { local name=$1 want=$2; shift 2; "$@" > "$C/$name.out" 2>&1; local rc=$?
  if { [ "$want" = 0 ] && [ $rc = 0 ]; } || { [ "$want" = F ] && [ $rc != 0 ]; }; then v=PASS; else v=FAIL; fi
  echo "CONTROL $name: rc $rc, wanted $([ "$want" = 0 ] && echo 0 || echo nonzero), $v" >> controls.out; }
sed -n '/^  # supplement 02: list ciphertext/,/^  ctl C8_overlap20_finds_none/p' "$P/pb243_job_v3.sh" > "$S/cut_controls.sh"
echo "lines cut: $(wc -l < "$S/cut_controls.sh")"
. "$S/cut_controls.sh"
cat controls.out
echo "== 3 overlap20 on a stand-in directory (one listed id, one other, one id-shaped other)"
mkdir -p "$S/ov/$(sed -n 2p "$L" | cut -d, -f4)" "$S/ov/junk" "$S/ov/2000.01.01.00.00.00_veh-0"
python3 -I -B "$P/pb_overlap20.py" "$L" "$S/ov" | tee "$S/overlap20.out"
python3 -I -B "$P/pb_overlap20.py" "$L" "$S/missing_dir"; echo "missing dir rc $? (want 2)"
echo "== 4 receipt243 on stand-ins"
mkdir -p "$S/r243"; printf 'a\nb\n' > "$S/ext.txt"; printf '%064d\n' 7 > "$S/identity.txt"; echo '{"x": 1}' > "$S/coverage.out"
H1=$(printf x | sha256sum | cut -c1-64); H2=$(printf y | sha256sum | cut -c1-64); H3=$(printf z | sha256sum | cut -c1-64)
printf '%s  dataset_summary.pkl\n%s  dataset_mapping.pkl\n%s  scenarios/sd_nuplan_v1.1_aa.pkl\n%s  scenarios/sd_nuplan_v1.1_bb.pkl\n' "$H1" "$H2" "$H3" "$H1" > "$S/scene_sums.txt"
python3 -I -B "$P/pb_receipt243.py" "$L" "$S/overlap20.out" "$S/ext.txt" "$S/scene_sums.txt" "$S/identity.txt" "$S/coverage.out" "$S/r243"; echo "rc $?"
python3 -I -B "$P/pb_receipt243.py" "$L" "$S/overlap20.out" "$S/ext.txt" "$S/scene_sums.txt" "$S/identity.txt" "$S/coverage.out" "$S/r243"; echo "existing output rc $? (want 2)"
echo "== 5 manifest check and its fixtures"
R1=$(sed -n 2p "$L" | cut -d, -f4); R2=$(sed -n 3p "$L" | cut -d, -f4)
OP=/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/
printf '{"batch_id": "dev-v1", "scenes": [{"recording_id": "%s", "actual_anchor_timestamp_us": 1, "scenario_id": "aa", "export_name": "sd_nuplan_v1.1_aa.pkl", "path": "%sscenarios/sd_nuplan_v1.1_aa.pkl", "sha256": "%s"}, {"recording_id": "%s", "actual_anchor_timestamp_us": 2, "scenario_id": "bb", "export_name": "sd_nuplan_v1.1_bb.pkl", "path": "%sscenarios/sd_nuplan_v1.1_bb.pkl", "sha256": "%s"}]}' "$R1" "$OP" "$H3" "$R2" "$OP" "$H1" > "$S/manifest.json"
python3 -I -B "$P/pb_manifest_check.py" "$S/manifest.json" "$S/r243/list_recording_ids.json" "$S/scene_sums.txt"; echo "rc $? (want 0)"
python3 -I -B "$P/pb_neg_fixtures241.py" manifest_rec "$S/manifest.json" "$S/m_rec.json"
python3 -I -B "$P/pb_manifest_check.py" "$S/m_rec.json" "$S/r243/list_recording_ids.json" "$S/scene_sums.txt"; echo "foreign recording rc $? (want 2)"
python3 -I -B "$P/pb_neg_fixtures241.py" manifest_sha "$S/manifest.json" "$S/m_sha.json"
python3 -I -B "$P/pb_manifest_check.py" "$S/m_sha.json" "$S/r243/list_recording_ids.json" "$S/scene_sums.txt"; echo "scene digest rc $? (want 2)"
echo "== 6 build receipt on a stand-in root"
T=$S/T; mkdir -p "$T/from243" "$T/inputs/plan" "$T/h5" "$T/safe" "$T/run" "$S/stub/h5py"
echo "__version__ = 'stub'" > "$S/stub/h5py/__init__.py"
cp "$S/r243/receipt243.json" "$S/r243/list_recording_ids.json" "$T/from243/"; cp "$S/scene_sums.txt" "$S/coverage.out" "$T/from243/"; cp "$S/identity.txt" "$T/from243/identity_sha256.txt"
cp "$S/manifest.json" "$T/inputs/plan/manifest.json"; echo '{"batch_id": "dev-v1", "x": 1}' > "$T/inputs/plan/plan_a.json"
cp "$P/protected_eligibility_param_v1.py" "$E/registered/eligibility_v1_0_1.py" "$E/registered/registered_counts.py" "$T/inputs/"
echo '{}' > "$T/h5/build_receipt.json"; echo '[{"key": "k1", "qualified": true}, {"key": "k2", "qualified": false}]' > "$T/safe/safe_keys.json"
python3 -I -B "$P/pb_manifest_check.py" "$T/inputs/plan/manifest.json" "$T/from243/list_recording_ids.json" "$T/from243/scene_sums.txt" > "$T/run/mcheck.out"
printf 'BYTES 0.h5: SAME; size 5 / 5; sha %s / %s\nBYTES provenance.jsonl: SAME; size 3 / 3; sha %s / %s\n' "$H2" "$H2" "$H3" "$H3" > "$T/run/bytes.out"
echo '{"bit_differences": 0, "partial_excluded": 0, "qualified": 1, "replaceable": 1, "source_eligibility_failed": 1}' > "$T/run/elig.out"
echo 'projection rows 2' >> "$T/run/elig.out"
PYTHONPATH="$S/stub" python3 -B "$P/pb_build_receipt.py" build rehearsal "$T" "$T/run" "$P/pb_listcheck.py" "$T/receipt/build_receipt_cl999b.json"; echo "build rc $? (want 0)"
python3 -I -B "$P/pb_build_receipt.py" check "$T/receipt/build_receipt_cl999b.json"; echo "check rc $? (want 0)"
python3 -I -B "$P/pb_neg_fixtures241.py" receipt_drop "$T/receipt/build_receipt_cl999b.json" h5_sha256 "$S/rdrop.json"
python3 -I -B "$P/pb_build_receipt.py" check "$S/rdrop.json"; echo "dropped field rc $? (want 2)"
printf 'BYTES 0.h5: SAME; size 5 / 5; sha %s / %s\nBYTES provenance.jsonl: SAME; size 3 / 3; sha %s / %s\n' "$H2" "$H1" "$H3" "$H3" > "$T/run/bytes.out"
PYTHONPATH="$S/stub" python3 -B "$P/pb_build_receipt.py" build rehearsal "$T" "$T/run" "$P/pb_listcheck.py" "$S/receipt_bad.json"; echo "unequal H5 rc $? (want 2)"
echo "hexflip $(python3 -I -B "$P/pb_neg_fixtures241.py" hexflip abc0) (want abc1)"
