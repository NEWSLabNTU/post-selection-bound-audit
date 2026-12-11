cd /home/thsxw/cl131/cl259_dirprior/v1
sha256sum dry_out/SUMMARY.json dry_out/RUN_CHECKS.json dry_out/PER_WINDOW_s*.csv dry.stderr dry.time run1.sh tests.log tests.rc dry.rc stage1.started stage1.done >&2
tar -cf - dry_out/SUMMARY.json dry_out/RUN_CHECKS.json dry.stderr dry.stdout dry.time run1.sh tests.log tests.rc dry.rc stage1.started stage1.done | gzip -n | base64 -w0
