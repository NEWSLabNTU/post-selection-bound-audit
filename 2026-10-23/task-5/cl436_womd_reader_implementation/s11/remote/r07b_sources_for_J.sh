# CL436 supplement 11, item J, read-only: source lines with file and line numbers. Replaces r07, whose last step
# searched a directory that does not exist (rc 1, nothing written). Named files only; each is tested before use.
U=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj
E=/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/lib/python3.9/site-packages
SN=$E/scenarionet
F=/mnt/evo/thsxw/womd_eval/formal_v1
D=/home/thsxw/cl436_womd_reader/dev_32
ST=/home/thsxw/cl131/cl196_womd_stage0/window_candidates_stage0_v2.py

show() {
  if [ ! -f "$1" ]; then echo "ABSENT $1"; return 0; fi
  echo "== $(sha256sum "$1")"
  local f=$1; shift
  for range in "$@"; do awk -v a="${range%-*}" -v b="${range#*-}" 'NR>=a && NR<=b {printf "%5d %s\n", NR, $0}' "$f"; echo "   ..."; done
}

show $SN/converter/waymo/utils.py 160-164 178-198
show $U/datasets/base_dataset.py 180-187 313-322 364-365 593-598 652-668 690-696
show $U/datasets/common_utils.py 131-166
show $U/models/autobot/autobot.py 150-160 334-335 345-348 379-383 438-450
show $ST 21-22 42-42 45-50
show $F/prepare_inputs_cl250.py 100-109 182-192
show $F/phase_b_r3/forward_cl250_r3.py 16-16 62-67 155-168 178-185
show $F/phase_b_s3/forward_cl250_s3.py 16-16 62-67 155-168
show $D/cl131/model_adapter.py 34-43 57-59
echo "== dev32 ledger module: store"
grep -nE "xy30|:30|run_window|def forward_" $D/cl131/ledger.py
echo "== dev32: no transform between stored values and the statistics"
grep -nE "center_gt_trajs|g\[:30|np.array\(g" $D/womdr/provider.py
grep -nE "truth\[sid\]|gt = truth|score_ledger_window" $D/womdr/seed_main.py
grep -nE "traj'\]|ys\[i\] = " $D/womdr/projection_sign.py
echo "== dev32: any rotation or rescaling in the reader modules (names only)"
grep -nE "rotate|heading|center_objects_world|transform" $D/womdr/*.py
echo "== unit comments of the WOMD proto, if the source is installed"
if [ -d $E/waymo_open_dataset ]; then
  find $E/waymo_open_dataset -name scenario.proto -o -name map.proto | while read -r p; do echo "-- $p"; grep -n -i "meter" "$p"; done
  for p in $E/waymo_open_dataset/protos/scenario_pb2.py; do test -f $p && sha256sum $p; done
else
  echo "ABSENT $E/waymo_open_dataset"
fi
echo "== end"
