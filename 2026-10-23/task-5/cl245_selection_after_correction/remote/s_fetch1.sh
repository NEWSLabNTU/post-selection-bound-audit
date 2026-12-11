cd /home/thsxw/cl131/cl245_corr2/v1
sha256sum dry_out/SUMMARY.json dry_out/RUN_CHECKS.json replay_out/REPLAY.json tests.log >&2
tar -cf - dry_out/SUMMARY.json dry_out/RUN_CHECKS.json replay_out tests.log dry.time replay.time dry.stderr replay.stderr run1.sh | gzip -n | base64 -w0
