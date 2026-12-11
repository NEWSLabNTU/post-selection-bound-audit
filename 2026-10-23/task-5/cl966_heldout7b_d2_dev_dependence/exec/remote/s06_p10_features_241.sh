# CL966 segment A, P10: SHA-256 of the five feature files bound in REPORT_CL231 section 2 (read-only, nice 19).
date '+%F %T %z'
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
nice -n 19 sha256sum "$F/x_oi.npy" "$F/x_o.npy" "$F/index_oi.npy" "$F/windows_index.csv" "$F/eval_windows.csv"
date '+%F %T %z'
