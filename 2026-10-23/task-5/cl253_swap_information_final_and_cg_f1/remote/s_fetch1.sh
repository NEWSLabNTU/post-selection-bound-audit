cd /home/thsxw/cl131/cl253_swapinfo/v1
sha256sum dry_out/* dry.stderr dry.time run1.sh tests.log stage1.started stage1.done dry.rc tests.rc >&2
tar -cf - dry_out/SUMMARY.json dry_out/RUN_CHECKS.json dry.stderr dry.stdout dry.time run1.sh tests.log stage1.started stage1.done dry.rc tests.rc | gzip -n | base64 -w0