# CL471 supplement 05: raw rehearsal outputs (text only; no stand-in data, no manifests), packed into the rehearsal directory and sent as base64.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "compute processes: [$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)]"
set -eC
R=/tmp3/thsxw_wf/cl471/rehearsal_s05_20261122T190841
echo "leftover rehearsal processes: $(pgrep -u thsxw -fc '[r]ehearsal_s05_20261122T190841' || true)"
echo "checkpoints in rehearsal: $(find $R -name '*.ckpt' | wc -l); run roots: $(find $R -path '*/train/formal-*' -type d | wc -l)"
echo "our processes: $(pgrep -u thsxw -fc '[t]rain_entry.py' || true) train_entry, $(pgrep -u thsxw -fc '[t]ools/formal_daemon' || true) formal daemon"
echo "apparent size of rehearsal: $(du -sb $R | cut -f1)"
A=$R/worlds/A_natural/w/tools
for n in make_frozen.py make_config.py; do diff /home/thsxw/wf_train/tools/$n $A/$n > $R/substitutions_$n.diff || true; done
cd $R
find driver.log substitutions_* worlds -type f \( -name driver.log -o -name 'substitutions_*' -o -name 'harness_*.log' -o -path '*/w/logs/*' -o -name daemon_state.json -o -name spawned.jsonl -o -name 'ALERT_*' -o -name '*INTERRUPTED*' -o -name 'formal-s*-v*.json' -o -name FREEZE_RECORD_f20.json \) | LC_ALL=C sort > raw_outputs.list
tar -czf raw_outputs.tgz -T raw_outputs.list
echo "FILES $(wc -l < raw_outputs.list)"
echo "SHA $(sha256sum raw_outputs.tgz | cut -d' ' -f1)"
echo "@@RAW"
base64 raw_outputs.tgz
echo "@@END"
