nvidia-smi
free -g
date -Iseconds
set -eu
code=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
feat=/home/thsxw/cl131/policy_pipeline_v1_0/features
sha256sum "$code/cl162/core.py" "$code/cl162/report.py" "$code/inputs/stat_inference.py"
/usr/bin/python3 -B -c 'import csv,importlib.util; p="/home/thsxw/cl131/policy_pipeline_v1_0/features/eval_windows.csv"; r=list(csv.DictReader(open(p,encoding="utf-8"))); print("cities",sorted({i["city_stratum"] for i in r})); print("vehicle_day format",r[0]["vehicle_day"]); print("scipy present",importlib.util.find_spec("scipy") is not None)'
