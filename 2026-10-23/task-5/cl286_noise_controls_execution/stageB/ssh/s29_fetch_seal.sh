# CL286 s29: read-only. Print SHAs and a base64 tar of the seal record, prediction list, POS records, K record and logs.
W=/home/thsxw/cl131/cl286_noise_controls_execution; DD=/home/thsxw/cl131/cl286_noise_controls_data
date -Ins
cd $W/stageB || exit 3
ls -l gates runs | grep -v "^total" | cut -c1-160
sha256sum gates/GATE_SEAL.json gates/PREDICTION_SHA256_CL286.txt gates/GATE_K.json gates/stage.rc runs/POS_*.json
wc -l gates/PREDICTION_SHA256_CL286.txt
du -sB1 $DD; ls $DD
df -B1 /home /mnt/evo | tail -2
echo === tar
tar czf - gates/GATE_SEAL.json gates/PREDICTION_SHA256_CL286.txt gates/GATE_K.json gates/stage.rc runs/POS_*.json logs/seal.log logs/seal.time logs/k.time logs/pos_*.time logs/pos_*.log logs/r_*.time logs/v_*.time logs/rinv.time 2>/dev/null | base64 -w 0
echo
echo === endtar
date -Ins
