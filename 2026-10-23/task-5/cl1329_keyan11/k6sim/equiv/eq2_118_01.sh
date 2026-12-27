# 118, own folder, synthetic only. Short run of tree E on the probe world, first 24 groups, with the
# count-cache size and peak RSS logged per group (driver 02). One CPU process in tmux k11_eq_E2.
# Also shows how far the two sweeps of driver 01 have come.
set +e
cd /home/thsxw/k11_k6sim
date +%Y-%m-%dT%H:%M:%S%z
test -e runs/eq2_E_01.jsonl && { echo "eq2_E_01 exists already"; exit 3; }
sha256sum k6groups_02.py
cat > runEQ2_01.sh <<'EOF'
#!/bin/bash
cd /home/thsxw/k11_k6sim
env CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  /home/thsxw/cl820/venv/bin/python -I -B k6groups_02.py probeE runs/eq2_E_01.jsonl 300 160 1280 2100 24 2>&1 | tee runs/eq2_E_01.term
echo "EXIT ${PIPESTATUS[0]} $(date +%Y-%m-%dT%H:%M:%S%z)" | tee -a runs/eq2_E_01.term
sleep 86400
EOF
tmux new-session -d -s k11_eq_E2 -c /home/thsxw/k11_k6sim "bash /home/thsxw/k11_k6sim/runEQ2_01.sh"
sleep 5
pgrep -u "$(id -u)" -af 'k6groups_0|k6synth_01' | cut -c1-140
for t in E A; do echo "eq_${t}_01 groups $(grep -c '"event": "group"' runs/eq_${t}_01.jsonl) last $(grep '"event": "group"' runs/eq_${t}_01.jsonl | tail -n 1 | grep -oE '"seconds": [0-9.]+')"; cat runs/eq_${t}_01.term | cut -c1-300; done
cat /proc/loadavg
exit 0
