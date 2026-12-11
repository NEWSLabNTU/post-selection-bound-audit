nvidia-smi
set -eu
cd /home/thsxw/cl131/planted_signal_cl739
date -Iseconds
for f in code_final/cl162/run_planted.py code_r4/cl162/run_planted.py code_r2/cl162/run_planted.py tools_final/test_cl739_supp11_p34.py runs/s11_final_P/supp07_readings.json runs/s11_final_G/supp07_readings.json runs/s07_r2_G/MANIFEST.json runs/s07_r2_P/MANIFEST.json labels/syn_noise inputs/object_ids_cache.json; do
  test -e "$f"
  echo "present $f"
done
for f in s12_final2b runs/s12_final2b_P runs/s12_final2b_G; do
  if test -e "$f" || test -L "$f"; then echo "EXISTS $f"; exit 3; fi
  echo "absent $f"
done
df -B1 --output=avail .
sha256sum code_final.tar inputs/object_ids_cache.json tools_final/test_cl739_supp11_p34.py
