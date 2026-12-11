cd /home/thsxw/cl131/policy_pipeline_v1_1_cl175
L="run.sh run.rc logs"
find $L -type f | sort | xargs sha256sum >&2
tar -cf - $L | base64 -w0
