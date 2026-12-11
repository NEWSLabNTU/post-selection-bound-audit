set -eu
TASK=/home/thsxw/cl131/cl286_noise_controls_execution
CANDIDATE=$TASK/amendment04_revision12_candidate
OPS=$TASK/amendment04_revision12_prelaunch
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd "$TASK"
printf '%s\n' 'ff3fc9778c40fd3cbe0ce8e5300feefd19c1d511be734592534526d0b58d61bb  release_rev12_supply_01/REMOTE_SUPPLY.tar' | sha256sum -c -
test ! -e "$CANDIDATE"
test ! -e "$OPS"
tar -xf release_rev12_supply_01/REMOTE_SUPPLY.tar
unset PYTHONOPTIMIZE
"$PY" -I -B "$CANDIDATE/amendment04/tests/verify_release_revision01.py" --release "$CANDIDATE/amendment04_release_reviewed_rev12" --approval "$CANDIDATE/RELEASE_APPROVAL_REV12.json" --approval-sha 840803a33c399b7f686cdb926a937655e662e2cbf73fb16e448c322bc3ee79f8 --snapshot "$OPS/SOURCE_REVIEW_CANDIDATE_REV12.json" --snapshot-sha 319419b1fd4e0b3a3f923d47918255e43f0e5aa3e92b49ab4e8b50cab2167f0d --v2 "$TASK/BINDINGS_CL286_TRUTH_v2.json" --v2-sha a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f --extract-new "$CANDIDATE/amendment04_release_verify_rev12" --tree "$CANDIDATE/amendment04_release_verify_rev12"
"$PY" -I -B "$OPS/install_revision12.py" "$TASK" "$CANDIDATE/amendment04_release_reviewed_rev12" "$CANDIDATE/amendment04_release_verify_rev12" rev12_20261202_01 6de82736a56a34315fa5ce30da58484036cbea24412fe618935ac8203c28823d 919f7f8d1ac7e52ce457a0743724a17f2043cc468be49621b791cf38f49c6ed8 0f96bc874f7d9fca58fc8f34e24637b71266a5caf35e21d665e4ecff38a0e5f6 816f7420c43654605dc08b34204f89070677d08d97574a97b405b7abadcaacce
"$PY" -I -B "$TASK/release_tools/verify_release_revision01.py" --release "$CANDIDATE/amendment04_release_reviewed_rev12" --approval "$CANDIDATE/RELEASE_APPROVAL_REV12.json" --approval-sha 840803a33c399b7f686cdb926a937655e662e2cbf73fb16e448c322bc3ee79f8 --snapshot "$OPS/SOURCE_REVIEW_CANDIDATE_REV12.json" --snapshot-sha 319419b1fd4e0b3a3f923d47918255e43f0e5aa3e92b49ab4e8b50cab2167f0d --v2 "$TASK/BINDINGS_CL286_TRUTH_v2.json" --v2-sha a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f --tree "$TASK"
