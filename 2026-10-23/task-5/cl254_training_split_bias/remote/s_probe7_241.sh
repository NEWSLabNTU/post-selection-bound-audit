date -Iseconds
echo "=== ledger_run.sh (seed 1)"; cat /home/thsxw/cl131/formal_s20261006/ledger_run.sh
echo "=== ledger run scripts of the other seeds"; ls /home/thsxw/cl131/formal_s20261007 /home/thsxw/cl131/formal_s20261008 | head -60
for f in /home/thsxw/cl131/formal_s20261007/ledger_run.sh /home/thsxw/cl131/formal_s20261008/ledger_run.sh; do test -f $f && { echo "=== $f"; cat $f; }; done
echo "=== bound_seed2.json"; sha256sum /home/thsxw/cl131/formal_s2026100[678]/code/bound_seed2.json; cat /home/thsxw/cl131/formal_s20261006/code/bound_seed2.json; echo
echo "=== cl131 package"; cd /home/thsxw/cl131/formal_s20261007/code && sha256sum cl131/*.py
echo "=== unitraj root used"; grep -r -l "unitraj-root" /home/thsxw/cl131/formal_s2026100[678]/*.sh 2>/dev/null | head
echo "=== cl162 v1.2 code sha"; cd /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code && sha256sum cl162/core.py cl162/report.py
python3 - <<'PY'
import re
src = open('/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/cl162/core.py').read()
for pat in (r'^SYSTEMS.*$', r'^K = .*$', r'^METRICS.*$', r'^SEL_TOL_MM.*$'):
    print(re.findall(pat, src, re.M))
PY
echo "=== dev feature dir"; ls /home/thsxw/cl131/policy_pipeline_v1_0/features | head -30
head -2 /home/thsxw/cl131/policy_pipeline_v1_0/features/eval_windows.csv
head -1 /home/thsxw/cl131/cl244_corr/real/out/PER_WINDOW_s20261006.csv | cut -c1-400
