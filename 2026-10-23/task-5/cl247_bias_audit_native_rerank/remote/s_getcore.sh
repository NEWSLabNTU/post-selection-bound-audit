V=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/cl162
sha256sum $V/core.py $V/report.py $V/labels.py >&2
base64 -w0 $V/core.py
