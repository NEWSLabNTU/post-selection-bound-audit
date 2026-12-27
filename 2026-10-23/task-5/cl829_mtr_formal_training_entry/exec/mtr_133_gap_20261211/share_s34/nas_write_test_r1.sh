set -eu; umask 077
P=/var/tmp/thsxw_mtr_womd_share_pkg_20261212; mkdir "$P" "$P/nas_test"; cat > "$P/nas_test/nas_write_test_r1.py" <<'PY'
@@PY@@
PY
[ "$(sha256sum < "$P/nas_test/nas_write_test_r1.py" | cut -d' ' -f1)" = @@SHA@@ ]; D=/var/tmp/thsxw_mtr_womd07_133_curves_20261212; cd "$D"
cat > "$P/nas_test/job.sh" <<JOB
cd $D; export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools" CURVE_SEED=07 CUDA_VISIBLE_DEVICES= CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
echo "TEST_START \$(date -Iseconds)"
runtime/bin/python -B $P/nas_test/nas_write_test_r1.py /var/tmp/thsxw_mtr_womd07_133_20261211/noise_void_float32_20261212/seg_3000_3750 /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/nas_write_test_20261212/seg_3000_3750
echo "TEST_EXIT \$? \$(date -Iseconds)"
JOB
nohup setsid bash "$P/nas_test/job.sh" > "$P/nas_test/job.log" 2>&1 < /dev/null &
sleep 20; cat "$P/nas_test/job.log"; echo SENT_END
