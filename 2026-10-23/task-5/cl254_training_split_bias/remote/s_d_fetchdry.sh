V=/home/thsxw/cl131/cl254_trainbias/v2
sha256sum $V/dry/out/DEV_TABLE.json $V/dry/out/RUN_CHECKS.json $V/dry/out/SUMMARY_DEV.json
echo "=== B64 DEV_TABLE"; gzip -n -c $V/dry/out/DEV_TABLE.json | base64 -w0; echo
echo "=== B64 RUN_CHECKS"; gzip -n -c $V/dry/out/RUN_CHECKS.json | base64 -w0; echo
echo "=== B64 SUMMARY_DEV"; gzip -n -c $V/dry/out/SUMMARY_DEV.json | base64 -w0; echo
echo "=== END"
