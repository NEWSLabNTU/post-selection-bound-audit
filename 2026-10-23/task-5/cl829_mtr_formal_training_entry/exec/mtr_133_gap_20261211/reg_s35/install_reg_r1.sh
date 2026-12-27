set -eu
# CL1017-35. On 139 first, then on 133 (first argument), run from the unpacked package folder: adds the registered-arithmetic noise
# programs and allotments to the three installed curve folders (only new names; nothing there is replaced), makes (139) or
# fetches (133) the 32 reference shards of seed 08, then starts one detached CPU job (nice 19): rehearsals of driver, segment
# check, zero check, queue and pull, then check T in full with 6 processes. No card, nothing deleted.
umask 077
HOST=$1; PKG=$PWD
case "$HOST" in 139) BASE=/mnt/wd/thsxw ;; 133) BASE=/var/tmp ;; esac
echo "BEGIN $(date -Iseconds) $HOST"; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo PACKAGE_OK
for s in 07 06 08; do D=$BASE/thsxw_mtr_womd${s}_${HOST}_curves_20261212
  [ "$(sha256sum < "$D/tools/noise_curve.py" | cut -d' ' -f1)" = 589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18 ]
  for f in noise_reg.py zero_reg.py t_full.py verify_reg_seg.py noise_reg_driver.sh REG_SETS.txt; do [ ! -e "$D/tools/$f" ]; cp "$f" "$D/tools/"; done
  for a in reg_0p1m reg_n2_0p01m; do [ ! -e "$D/tools/ALLOT_$a.txt" ]; cp "tables/ALLOT_${HOST}_s${s}_$a.txt" "$D/tools/ALLOT_$a.txt"; done
  echo "FOLDER_OK $s"
done
D=$BASE/thsxw_mtr_womd08_${HOST}_curves_20261212; cd "$D"; [ ! -e ref_formal ]
if [ "$HOST" = 139 ]; then runtime/bin/python -I -B tools/make_ref_s08.py make /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal "$D"
else S=/mnt/wd/thsxw/thsxw_mtr_womd08_139_curves_20261212
  ssh -n -i /home/thsxw/.ssh/id_pull139 -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=yes \
    -o UserKnownHostsFile=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139 thsxw@10.4.42.139 "test -s $S/REF_READY.json && tar -C $S -cf - ref_formal ZERO_N2_WINDOWS_32.json" | tar --no-same-owner -xf -
  runtime/bin/python -I -B tools/make_ref_s08.py check "$D"; fi
cat REF_READY.json | cut -c1-400; cd "$PKG"; mkdir t
cat > check_job.sh <<JOB
export OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
echo "JOB_START \$(date -Iseconds)"; cd $PKG
bash rehearse_reg_queue_r1.sh $PKG/reg_queue_r1.sh $PKG/rehearsal_queue_01
[ $HOST = 133 ] && bash rehearse_reg_pull_r1.sh $PKG/pull_139_reg_r1.sh $PKG/tables/PULL_139.txt $PKG/rehearsal_pull_01
for s in 07 06 08; do bash rehearse_reg_driver_r1.sh $BASE/thsxw_mtr_womd\${s}_${HOST}_curves_20261212 \$s $HOST; echo "DRIVER_END \$s \$(date -Iseconds)"; done
D=$BASE/thsxw_mtr_womd07_${HOST}_curves_20261212; cd \$D
export PYTHONPATH="\$D/shared/code/derived:\$D/shared/repos/MetaDrive:\$D/shared/repos/ScenarioNet:\$D/tools" CURVE_SEED=07 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
echo "T_BEGIN \$(date -Iseconds)"
runtime/bin/python -B tools/t_full.py control $PKG/t/control.json 2>&1 | grep -v Warning | tail -n 45
echo "T_CONTROL_END \$(date -Iseconds)"
F=/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal/w; [ $HOST = 139 ] || F=
runtime/bin/python -B tools/t_full.py s0 $PKG/t/s0.json $BASE/thsxw_mtr_womd07_${HOST}_curves_20261212/ref_formal/w $BASE/thsxw_mtr_womd06_${HOST}_curves_20261212/ref_formal/w $BASE/thsxw_mtr_womd08_${HOST}_curves_20261212/ref_formal/w \$F 2>&1 | grep -v Warning | tail -n 8
echo "T_S0_END \$(date -Iseconds)"
seq 0 50 5857 | xargs -P 6 -I{} bash -c 'a={}; b=\$((a+50)); [ \$b -gt 5858 ] && b=5858; runtime/bin/python -B tools/t_full.py full \$a \$b $PKG/t/part_\$(printf %04d \$a).json > $PKG/t/part_\$(printf %04d \$a).log 2>&1 || echo "T_PART_FAILED \$a"'
echo "T_PARTS_END \$(date -Iseconds)"
runtime/bin/python -I -B tools/t_full.py sum full_inputs/INPUT.json $PKG/t/part_*.json
echo "JOB_DONE \$(date -Iseconds)"
JOB
nohup setsid nice -n 19 ionice -c 3 bash "$PKG/check_job.sh" > "$PKG/check_job.log" 2>&1 < /dev/null &
df -B1 --output=avail,target "$BASE" | tail -n 1; echo INSTALL_REG_END
