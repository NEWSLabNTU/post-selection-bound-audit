# CL471 supplement 06: raw outputs of the candidates' rehearsal (regular text files only; links are not followed), sent as base64.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "compute processes: [$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)]"
date -Iseconds
echo "AVAIL /home $(df -B1 --output=avail /home | tail -1 | tr -d ' ')"
echo "AVAIL /tmp3 $(df -B1 --output=avail /tmp3 | tail -1 | tr -d ' ')"
echo "OUR_HOME wf_train $(du -sB1 /home/thsxw/wf_train | cut -f1)"
echo "repack ok markers: $(ls /tmp3/thsxw_wf/repack/markers/*.ok | wc -l)"
set -eC
R=/tmp3/thsxw_wf/cl471/rehearsal_s06_candidates_20261122T201611
cd $R
find run.log start.log extra.log inputs_before.sha256 worlds start_worlds -type f \( -name '*.log' -o -path '*/w/logs/*' -o -path '*/formal_logs/*' -o -name daemon_state.json -o -name spawned.jsonl -o -name 'ALERT_*' -o -name '*INTERRUPTED*' -o -name 'inputs_before.sha256' \) | LC_ALL=C sort -u > raw_outputs.list
tar -czf raw_outputs.tgz -T raw_outputs.list
echo "FILES $(wc -l < raw_outputs.list)"
echo "SHA $(sha256sum raw_outputs.tgz | cut -d' ' -f1)"
echo "@@RAW"
base64 raw_outputs.tgz
echo "@@END"
