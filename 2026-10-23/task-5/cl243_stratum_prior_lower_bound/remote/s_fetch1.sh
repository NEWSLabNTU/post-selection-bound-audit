cd /home/thsxw/cl131/cl243_prior/v1
sha256sum dry_out/* tests.log dry.time dry.stderr >&2
tar -cf - dry_out/SUMMARY.json dry_out/RUN_CHECKS.json tests.log dry.time dry.stderr run1.sh | gzip -n | base64 -w0
