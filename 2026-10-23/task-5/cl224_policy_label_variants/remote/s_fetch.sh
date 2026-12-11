cd /home/thsxw/cl131/policy_pipeline_v1_2_cl224
L="run.sh run.rc logs runs/diag_additive runs/diag_loso_mean runs/own/CONFIG.json runs/own/MANIFEST.json runs/additive/MANIFEST.json runs/loso_mean/MANIFEST.json"
find $L -type f | sort | xargs sha256sum >&2
tar -cf - $L | base64 -w0
