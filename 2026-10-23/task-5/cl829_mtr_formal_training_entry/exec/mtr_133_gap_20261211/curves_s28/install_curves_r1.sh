set -eu
# On 133 or 139 (first argument), run from the unpacked package folder: builds one curve folder per seed (07, 06, 08) from that
# seed's 0.1 m folder on the same host (only read), then starts one detached CPU job (nice 19): preflight of the three seeds,
# driver rehearsal with wrong-amplitude cases, queue rehearsal, and on 133 the pull rehearsal. No card, nothing deleted.
umask 077
HOST=$1; PKG=$PWD
case "$HOST" in
  139) BASE=/mnt/wd/thsxw; D07=/var/tmp/thsxw_mtr_womd07_139_noise_20261212; AL=ALLOT_139_r1.txt; RES='{"components": {"margin_wd": 100000000000}}' ;;
  133) BASE=/var/tmp; D07=/var/tmp/thsxw_mtr_womd07_133_20261211; AL=ALLOT_133_r1.txt; RES='{"components": {"dense_08_ledger": 29016860839}}' ;;
esac
echo "BEGIN $(date -Iseconds) $HOST"; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo PACKAGE_OK
N06=$BASE/thsxw_mtr_womd06_${HOST}_noise_20261212; N08=$BASE/thsxw_mtr_womd08_${HOST}_noise_20261212
for s in 07 06 08; do
  case $s in 07) F=$D07; CF=config_s07_a0008.json; CK='epoch=040-bc707b8aed7014791.ckpt.replica';; 06) F=$N06; CF=config_s06_a0016.json; CK='epoch=040-bc48603ed12b14ec1.ckpt.replica';; 08) F=$N08; CF=config_s08_a0004.json; CK='epoch=040-bc75ecbce4eb34e50.ckpt.replica';; esac
  D=$BASE/thsxw_mtr_womd${s}_${HOST}_curves_20261212; mkdir "$D" "$D/tools" "$D/logs"
  ln -s "$(readlink -f "$F/runtime")" "$D/runtime"; ln -s "$(readlink -f "$F/full_inputs")" "$D/full_inputs"
  cp "$N06/FULL_INPUTS_VERIFIED_133.json" "$D/"; cp -r "$N06/shared" "$D/shared"
  [ "$(cd "$D/shared" && find . -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum | cut -d' ' -f1)" = a29c40f1adc0553fac580457f18bc50652fe95a02b141881ef7906ac3364e417 ]
  cp -L "$F/$CF" "$F/$CK" "$F/$CK.tensor_digests.json" "$D/"
  for f in space_gate_r2.py nas_copy_r2.sh PLAN_S07_0P1M.txt; do cp "$N06/tools/$f" "$D/tools/"; done; (cd "$D/tools" && sha256sum -c --quiet --strict "$PKG/TOOLS_REUSED_SHA256.txt")
  for f in noise_curve.py verify_curve_seg.py noise_curve_driver.sh preflight_curve.py make_ref_s08.py CURVE_AMPS.txt; do cp "$PKG/$f" "$D/tools/"; done
  case $s in 07) cp "$PKG/zero_n2_s07_133.py" "$D/tools/";; *) cp "$PKG/zero_n2_s$s.py" "$D/tools/";; esac
  cp "$PKG/$AL" "$D/tools/ALLOT.txt"; echo "$RES" > "$D/RESERVE.json"
  if [ $s != 08 ]; then cp -r "$F/ref_formal" "$D/ref_formal"
    if [ $s = 07 ]; then cp "$F/tools/ZERO_N2_WINDOWS_32.json" "$D/"; else cp "$F/ZERO_N2_WINDOWS_32.json" "$D/"; fi
    "$D/runtime/bin/python" -I -B "$D/tools/make_ref_s08.py" check "$D"; fi
  echo "FOLDER_OK $s $(du -sb "$D" | cut -f1) $(sha256sum < "$D/$CK" | cut -c1-16)"
done
cat > "$PKG/check_job.sh" <<JOB
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
echo "JOB_START \$(date -Iseconds)"
for s in 07 06 08; do D=$BASE/thsxw_mtr_womd\${s}_${HOST}_curves_20261212; cd \$D
  ( export PYTHONPATH="\$D/shared/code/derived:\$D/shared/repos/MetaDrive:\$D/shared/repos/ScenarioNet:\$D/tools" CURVE_SEED=\$s
    export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610\$s PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
    CUDA_VISIBLE_DEVICES= runtime/bin/python -B tools/preflight_curve.py 2>&1 | grep -v Warning | tail -n 28 )
  echo "PREFLIGHT_END \$s \$(date -Iseconds)"
  bash $PKG/rehearse_driver_r1.sh \$D \$s $HOST; echo "DRIVER_END \$s \$(date -Iseconds)"
done
cd $PKG; bash rehearse_curve_queue_r1.sh $PKG/curve_queue_r1.sh $PKG/rehearsal_queue_01
[ $HOST = 133 ] && bash rehearse_pull_r1.sh $PKG/pull_139_curves_r1.sh $PKG/rehearsal_pull_01
echo "JOB_DONE \$(date -Iseconds)"
JOB
nohup setsid nice -n 19 ionice -c 3 bash "$PKG/check_job.sh" > "$PKG/check_job.log" 2>&1 < /dev/null &
df -B1 --output=avail,target "$BASE" | tail -n 1; echo INSTALL_CURVES_END
