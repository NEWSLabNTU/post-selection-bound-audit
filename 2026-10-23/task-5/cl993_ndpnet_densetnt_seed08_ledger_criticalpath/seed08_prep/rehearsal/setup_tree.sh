set -eu
# Build the stand-in 118 tree at the REAL paths inside local WSL (root), from the fixture folder. Local only.
# Usage: bash setup_tree.sh <fixture dir (WSL path)> <standin dir (WSL path)>
# Ends any process left by an earlier case (waiter, runner, stand-ins) and rebuilds the tree from scratch.
FX=$1
SD=$2
R=/home/thsxw/ndpnet_womd_prep_20261202
C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
S=/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007
V=/home/thsxw/cl820/cl823/venv/bin
pkill -KILL -f /home/thsxw/ 2>/dev/null || true
pkill -KILL -f /opt/standin/ 2>/dev/null || true
pkill -KILL -f 'sleep 7777' 2>/dev/null || true
sleep 0.5
rm -rf /home/thsxw /mnt/renegade /opt/standin
mkdir -p "$R/two_seed_launcher" "$R/ndpnet/formal" "$R/deps" "$R/formal_06_07/20261007" "$C" "$S" "$D/formal_20261007" "$V" /opt/standin/bin
cp "$FX/train_seed.py" "$R/two_seed_launcher/train_seed.py"
cp "$FX/train_womd.py" "$FX/womd_data.py" "$R/ndpnet/formal/"
cp "$FX/full_build_receipt.json" "$R/full_build_receipt.json"
cp "$FX/order_20261008.jsonl" "$C/order_20261008.jsonl"
cp "$FX"/stores/*.sqlite "$S/"
cp "$FX/last.pt" "$D/formal_20261007/last.pt"
cp "$SD/nvidia-smi" /opt/standin/bin/nvidia-smi
cp "$SD/python" "$V/python"
cp "$SD/train_seed.py" "$SD/run_serial.sh" "$SD/pre_ok.sh" "$SD/pre_slow.sh" /opt/standin/
chmod +x /opt/standin/bin/nvidia-smi "$V/python"
sleep 2
# the 06/07 launch record: hashing began after the stores were written (as on 118, line 1 = start of hashing)
python3 -B "$SD/write_identity_log.py" "$R/full_build_receipt.json" "$R/formal_06_07/identity.log"
echo "BEGIN_SEED 20261007 stand-in" > "$R/formal_06_07/supervisor.log"
echo '{"note": "stand-in NDPNet 07 log"}' > "$R/formal_06_07/20261007.log"
echo '{"note": "stand-in DenseTNT 07 log"}' > "$D/formal_20261007.log"
# stand-in DenseTNT supervisor: a long sleep whose identity goes into formal_supervisor.launch.json
setsid sleep 7777 </dev/null >/dev/null 2>&1 &
sp=$!
sleep 0.5
python3 -B "$SD/write_launch_json.py" "$sp" "$D/formal_supervisor.launch.json"
echo "SETUP_DONE supervisor_standin $sp"
