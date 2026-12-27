set -eu
# On 133 or 139 (first argument), run from the unpacked package folder: builds the noise folders of seeds 06 and 08 beside
# the seed-07 ones (139: on /mnt/wd, 2.4 TB free, so that the root partition keeps its space for the seed-08 certificate),
# then starts one detached CPU job (nice 19): path preflight of both seeds, mechanics smoke of both drivers on 4 windows,
# queue rehearsal Q1-Q7. No card, nothing deleted; the seed-07 and seed-08 folders are only read.
umask 077
HOST=$1; PKG=$PWD; W=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
case "$HOST" in
  139) BASE=/mnt/wd/thsxw; D07=/var/tmp/thsxw_mtr_womd07_139_noise_20261212; R8=/var/tmp/thsxw_mtr_womd08_139_20261212; AL=ALLOT_139_r1.txt; RES='{"components": {"margin_wd": 100000000000}}' ;;
  133) BASE=/var/tmp; D07=/var/tmp/thsxw_mtr_womd07_133_20261211; R8=/var/tmp/thsxw_mtr_womd08_133_20261212; AL=ALLOT_133_r1.txt; RES='{"components": {"dense_08_ledger": 29016860839}}' ;;
esac
echo "BEGIN $(date -Iseconds) $HOST"; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo PACKAGE_OK
C6='epoch=040-bc48603ed12b14ec1.ckpt.replica'; C8='epoch=040-bc75ecbce4eb34e50.ckpt.replica'
for s in 06 08; do
  D=$BASE/thsxw_mtr_womd${s}_${HOST}_noise_20261212; mkdir "$D" "$D/tools" "$D/noise"
  ln -s "$(readlink -f "$D07/runtime")" "$D/runtime"; ln -s "$(readlink -f "$D07/full_inputs")" "$D/full_inputs"
  cp "$D07/FULL_INPUTS_VERIFIED_133.json" "$D/"; cp -r "$D07/shared" "$D/shared"
  a=$(cd "$D07/shared" && find . -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum | cut -d' ' -f1); b=$(cd "$D/shared" && find . -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum | cut -d' ' -f1)
  [ "$a" = "$b" ]; echo "SHARED_COPY $s $(find "$D/shared" -type f | wc -l) $b"
  for f in space_gate_r2.py verify_seg_133.py nas_copy_r2.sh PLAN_S07_0P1M.txt PLAN_SMOKE.txt; do cp "$D07/tools/$f" "$D/tools/"; done
  cp "$PKG/$AL" "$D/tools/ALLOT.txt"
  (cd "$D/tools" && sha256sum -c --quiet --strict "$PKG/TOOLS07_SHA256.txt")
  for f in zero_n2_s$s.py noise_s$s.py noise_driver_s$s.sh make_ref_s08.py preflight_noise_seed.py; do cp "$PKG/$f" "$D/tools/"; done
  echo "$RES" > "$D/noise/RESERVE.json"
done
D=$BASE/thsxw_mtr_womd06_${HOST}_noise_20261212; REF=$W/s06_noise_ref_20261212
(cd "$REF" && sha256sum -c --quiet --strict SHA256SUMS.txt)
cp "$REF/config_s06_a0016.json" "$D/"; cp "$REF/ZERO_N2_WINDOWS_32_S06.json" "$D/ZERO_N2_WINDOWS_32.json"; mkdir -p "$D/ref_formal/w"
for f in "$REF"/ref_formal/w__*.npz; do g=$(basename "$f"); cp "$f" "$D/ref_formal/w/${g#w__}"; done
cp "$W/20261006/$C6" "$W/20261006/$C6.tensor_digests.json" "$D/"
"$D/runtime/bin/python" -I -B "$D/tools/make_ref_s08.py" check "$D"
D=$BASE/thsxw_mtr_womd08_${HOST}_noise_20261212
cp "$R8/config_s08_a0004.json" "$R8/$C8" "$R8/$C8.tensor_digests.json" "$D/"
sha256sum "$BASE"/thsxw_mtr_womd0[68]_${HOST}_noise_20261212/epoch=040-*.replica | cut -c1-64
cat > "$PKG/check_job.sh" <<JOB
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
echo "JOB_START \$(date -Iseconds)"
for s in 06 08; do D=$BASE/thsxw_mtr_womd\${s}_${HOST}_noise_20261212; cd \$D
  ( export PYTHONPATH="\$D/shared/code/derived:\$D/shared/repos/MetaDrive:\$D/shared/repos/ScenarioNet:\$D/tools"
    export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610\$s PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
    CUDA_VISIBLE_DEVICES= runtime/bin/python -B tools/preflight_noise_seed.py zero_n2_s\$s 2>&1 | grep -v Warning | tail -n 4
    echo "-- must be refused: the other seed's hash seed"; PYTHONHASHSEED=20261007 CUDA_VISIBLE_DEVICES= runtime/bin/python -B tools/preflight_noise_seed.py zero_n2_s\$s 2>&1 | tail -n 1 | cut -c1-200 )
  mkdir -p smoke; echo '{"components": {"smoke": 1}}' > smoke/RESERVE.json; printf 'seg_0000_0002\nseg_0002_0004\n' > tools/ALLOT_SMOKE.txt
  NOISE_D=\$D NOISE_HOST=$HOST PLAN_SHA=39fc019f41b47844d49cd914a8a08666eb3357f55c9bd202fdfb2a2ea027de06 PLAN_FILE=tools/PLAN_SMOKE.txt NOISE_MODE=synthetic NAS_PARENT= NOISE_ALLOT=tools/ALLOT_SMOKE.txt NOISE_ROOT=smoke bash tools/noise_driver_s\$s.sh > smoke_driver.log 2>&1
  for i in \$(seq 1 30); do [ "\$(ls smoke/*/SEG_VERIFIED.json 2>/dev/null | wc -l)" = 2 ] && break; sleep 2; done
  grep -E '^(NOISE_DRIVER|NOISE_SEGMENT_EXIT)' smoke_driver.log | cut -c1-140; echo "SMOKE_VERIFIED \$s \$(ls smoke/*/SEG_VERIFIED.json | wc -l)"
done
cd $PKG; bash rehearse_queue_r1.sh $PKG/noise_queue_r1.sh $PKG/rehearsal_01
echo "JOB_DONE \$(date -Iseconds)"
JOB
nohup setsid nice -n 19 ionice -c 3 bash "$PKG/check_job.sh" > "$PKG/check_job.log" 2>&1 < /dev/null &
df -B1 --output=avail,target "$BASE" | tail -n 1; echo INSTALL_NOISE_END
