set -u
date -Iseconds
sha256sum /home/thsxw/cl131/cl259_dirprior/v1/dry_out/PER_WINDOW_s2026100[678].csv
sha256sum /home/thsxw/cl131/cl259_dirprior/real/out/PER_WINDOW_s2026100[678].csv
sha256sum /home/thsxw/cl131/formal_s2026100[678]/code/bound_seed2.json
sha256sum /home/thsxw/cl131/cl240_placebo/v1/config_real.json /home/thsxw/cl131/cl240_placebo/real/out/PER_WINDOW_s2026100[678].csv
sha256sum /home/thsxw/cl131/formal_s20261006/cl182/desc/out/window_quantities.csv /home/thsxw/cl131/cl152_desc/out/window_quantities.csv /home/thsxw/cl131/formal_s20261008/cl167/desc/out/window_quantities.csv
sha256sum /home/thsxw/cl131/cl253_swapinfo/v1/dry_out/PER_WINDOW_s2026100[678].csv /home/thsxw/cl131/cl253_swapinfo/real/out/PER_WINDOW_s2026100[678].csv
python3 - <<'PY'
import json
c = json.load(open('/home/thsxw/cl131/cl240_placebo/v1/config_real.json'))
print([(s['system'], s['no']) for s in c['seeds']])
PY
ls -la /home/thsxw/cl131/cl1005_multiobj
echo === end
