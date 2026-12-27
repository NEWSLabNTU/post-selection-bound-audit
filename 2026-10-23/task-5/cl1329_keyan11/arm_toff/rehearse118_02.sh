# Rehearsal on 118, synthetic tables only, inside my own folder. Not 241, no real table.
cd /home/thsxw/k11_k6sim
sha256sum arm241_toff_r2.py toff29_r2.py gain20.py arm20.py tables21.py rehearse_toff_r2.py
/home/thsxw/cl820/venv/bin/python -I -B rehearse_toff_r2.py /home/thsxw/k11_k6sim/toff_rehearsal_02 /home/thsxw/k11_k6sim 2>&1 | tail -n 40
echo "rehearsal exit ${PIPESTATUS[0]}"
pgrep -u "$(id -u)" -af 'k6synth_01.py treeB' | cut -c1-80 || echo "timing process gone"
