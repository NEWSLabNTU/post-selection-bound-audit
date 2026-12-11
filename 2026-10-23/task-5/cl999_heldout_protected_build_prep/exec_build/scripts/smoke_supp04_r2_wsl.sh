#!/bin/bash
# CL999B supplement 04 local smoke (own tooling; stand-in rows and sums, the real CL133 plan file; nothing sent).
# usage: wsl bash smoke_supp04_wsl.sh S     (S = an empty scratch directory)
#  1 pb_make_plan_v2.py directly: 40e9 equals v1 (same arguments, same output path), 80e9 differs in limit_bytes only;
#    refusals write nothing
#  2 the supplement-04 control lines of prod/pb241_job_v4.sh, cut verbatim, run with stand-ins (CK = plain python3)
#  3 the checks can fail: P3's comparison against the 80e9 output and P4's key list with '-' must not pass
set -u
exec 2>&1
E=/mnt/d/Codex/2026-10-23/task-5/cl999_heldout_protected_build_prep/exec_build
P0=$E/prod
S=$1
PLAN133=/mnt/d/Codex/2026-10-23/task-5/cl133_dev_to_241_and_783/deploy/plan_cl133_b1.json
PLAN_SHA133=d64482cc81ac891d14fe4eb76c9cdf8f50dde91e842139afa7c1de76062d1567
T=$S/T; I=$T/inputs; F=$T/from243; N=$T/neg; J=$T/run
mkdir -p "$I" "$F" "$N" "$J" "$T/h5" "$S/R3/inputs"
cp "$P0/pb_make_plan.py" "$P0/pb_make_plan_v2.py" "$P0/pb_plan_compare.py" "$I/"; cp "$PLAN133" "$I/plan_cl133_b1.json"
H1=$(printf x | sha256sum | cut -c1-64); H2=$(printf y | sha256sum | cut -c1-64); H3=$(printf z | sha256sum | cut -c1-64)
echo '{"rows": [{"recording_id": "2000.01.01.00.00.00_veh-0", "actual_anchor_timestamp_us": 1, "start_token": "aa"}, {"recording_id": "2000.01.01.00.00.00_veh-0", "actual_anchor_timestamp_us": 2, "start_token": "bb"}]}' > "$F/rows.cbound.json"
printf '%s  dataset_summary.pkl\n%s  dataset_mapping.pkl\n%s  scenarios/sd_nuplan_v1.1_aa.pkl\n%s  scenarios/sd_nuplan_v1.1_bb.pkl\n' "$H1" "$H2" "$H3" "$H1" > "$F/scene_sums.txt"
echo '{"h5_limit_bytes": 80000000000, "reservation_bytes": 80000000000, "other": 1}' > "$T/h5/build_receipt.json"
G=("$F/rows.cbound.json" "$F/scene_sums.txt" "$I/plan_cl133_b1.json" "$PLAN_SHA133" "$T")
echo "== 1 direct runs"
python3 -I -B "$I/pb_make_plan.py" "${G[@]}" "$S/R3/inputs/plan"; echo "v1 (stand-in r3 reference) rc $?"
python3 -I -B "$I/pb_make_plan_v2.py" "${G[@]}" "$I/plan" --limit-bytes 80000000000; echo "v2 80e9 (the build plans) rc $?"
echo "== 2 supplement-04 control lines of pb241_job_v4.sh, verbatim"
CK=(python3 -I -B); PY=python3; LIMIT=80000000000; PB_R3_REF=$S/R3; cd "$J"; : > controls.out
sed -n '/^  # supplement 04 item 2: the plan generator v2/,/^  echo "INFO plan_a keys differing from r3/p' "$P0/pb241_job_v4_r2.sh" > "$S/cut.sh"
echo "lines cut: $(wc -l < "$S/cut.sh")"
. "$S/cut.sh"
cat controls.out
P=$N/plan
echo "== 3 the checks can fail"
cmp -s "$P/x_v1/plan_a.json" "$P/x_80/plan_a.json" && echo "v1 vs 80e9 plan_a equal: yes (BAD)" || echo "v1 vs 80e9 plan_a equal: no (as wanted)"
python3 -I -B "$I/pb_plan_compare.py" keys "$P/x_40/plan_a.json" "$P/x_80/plan_a.json" -; echo "keys with '-' rc $? (want 1)"
python3 -I -B "$I/pb_plan_compare.py" get "$P/x_80/plan_a.json" limit_bytes
echo "refusal outputs present: $(ls "$P" | grep -c '^N[0-9]*_plan_limit_[a-z_]*$') (want 0)"
