nvidia-smi -L
# CL992-S3 phase A step 1 (c), 142, read-only: where the formal daemon takes the training entry from;
# the Wayformer scheduler lines; free/df again.  Only /tmp3/thsxw_wf/formal_v3_2 and /home/thsxw/cl464.
F=/tmp3/thsxw_wf/formal_v3_2
U=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch
echo "=== date"; date -Iseconds
echo "=== tools digests"; sha256sum $F/tools/formal_daemon_v3_2.py $F/tools/make_config_v2.py
echo "=== daemon: lines naming entry / code / python / cmd"; grep -n -E "entry|ENTRY|code_dir|CODE|train_entry|interpreter|Popen|argv|cmd" $F/tools/formal_daemon_v3_2.py | cut -c1-240 | head -80
echo "=== make_config: lines naming entry / code"; grep -n -E "entry|ENTRY|code_dir|CODE|train_entry|unitraj_root" $F/tools/make_config_v2.py | cut -c1-240 | head -60
echo "=== preconditions s20261008"; cat $F/logs/formal-s20261008-v1.preconditions.txt; echo
echo "=== wayformer.py 170-205"; sed -n '170,205p' $U/unitraj/models/wayformer/wayformer.py
echo "=== base_model.py configure_optimizers / scheduler"; grep -n -E "configure_optimizers|lr_scheduler|interval|OneCycle|MultiStep|scheduler" $U/unitraj/models/base_model/base_model.py | head -20
echo "=== train.py 30-70"; sed -n '30,70p' $U/unitraj/train.py
echo "=== free -b"; free -b
echo "=== df /tmp3"; df -B1 /tmp3
echo "=== date end"; date -Iseconds
