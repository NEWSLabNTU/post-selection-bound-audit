cd /home/thsxw/cl131/cl1005_multiobj/v3
sha256sum dry_out/* >&2
tar -cf - dry_out/SUMMARY.json dry_out/RUN_CHECKS.json | base64 -w0
echo
