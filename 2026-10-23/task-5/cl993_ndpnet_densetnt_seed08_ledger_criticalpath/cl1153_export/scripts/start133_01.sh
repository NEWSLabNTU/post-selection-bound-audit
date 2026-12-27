nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1153 on 133: start the export job in its own tmux session.
set -eu
J=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/cl1153_recv_export; cd "$J"; sha256sum -c --quiet <<'SUMS'
73aec72907939904ab7a56551c7d8636a66be242c886d7781e954b45cce752dc  ACCEPTANCE_PLAN_CL1153.md
6d6a9027c5ee92ecdbb12077f2ae9a85046c42ff94bb8d118ed14aecb1dfa51a  code/config_133.json
718563da9cc197675aedbd3898a53fd7a409fcc2d3ecaced38a6ea15aa8cbd32  code/export_first30.py
98c582e290c1306d85daa314a503ba4d1a9788dcb93354e0e96ac6421c410f95  code/export_job.sh
52e018273c815060674b0a535f5168761b76b4d444e3b6d7b0b0f11bff1b0b60  code/must_fail.py
5a1deb3be5a0046dc1577f1f75887b9d4914a692ad5ae233175148cd9899bfb6  code/verify_first30.py
SUMS
echo DIGESTS_OK
if tmux has-session -t "=cl1153_export" 2>/dev/null; then echo "REFUSED: session exists"; exit 1; fi
if test -e "$J/job.log"; then echo "REFUSED: job.log exists"; exit 1; fi
tmux new-session -d -s cl1153_export "bash $J/code/export_job.sh >> $J/job.log 2>&1"
sleep 8; tmux ls; tmux list-panes -t "=cl1153_export:" -F 'pane pid #{pane_pid}'; cat "$J/job.log"; echo "END $(date -Is)"
