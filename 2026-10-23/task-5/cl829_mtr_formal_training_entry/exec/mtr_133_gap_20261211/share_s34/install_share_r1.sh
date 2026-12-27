set -eu
# CL1020-34 section B, on 139 first, then on 133 (first argument), run from the unpacked package folder. 133: adds noise_share.py to the
# three installed curve folders (new name only). Then one detached CPU job (nice 19): queue rehearsal; 139: the claim table asked by both hosts
# at once; 133: driver rehearsals against the installed drivers with the output on the real NAS, then the second write measurement
# after the first one ended. No card, nothing started for real, nothing deleted.
umask 077
HOST=$1; PKG=$PWD; echo "BEGIN $(date -Iseconds) $HOST"; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo PACKAGE_OK; command -v flock
C139=/mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212/claim_ssh_test; TS=$(sha256sum < SHARE_TABLE.txt | cut -d' ' -f1)
if [ "$HOST" = 139 ]; then mkdir "$C139"; cp claim_r1.sh SHARE_TABLE.txt "$C139/"
cat > check_job.sh <<JOB
echo "JOB_START \$(date -Iseconds)"; cd $PKG
bash rehearse_share_queue_r1.sh $PKG $PKG/rehearsal_queue_01
echo "QUEUE_REHEARSAL_END \$(date -Iseconds)"
for i in \$(seq 1 5400); do [ -n "\$(ls $C139/claims 2>/dev/null)" ] && break; sleep 1; done
k=1; while :; do r=\$(bash $C139/claim_r1.sh 139-\$k 139 all $TS); echo "T139 \$k \$r"; case "\$r" in CLAIMED*) k=\$((k+1));; "NONE_LEFT all") break;; esac; sleep 0.4; done
echo "CLAIM_TEST rows \$(ls $C139/claims | wc -l) by 139 \$(cat $C139/claims/* | grep -c '^139-') by 133 \$(cat $C139/claims/* | grep -c '^133-') tokens \$(cut -d' ' -f1 $C139/claims/* | sort -u | wc -l)"
echo "JOB_DONE \$(date -Iseconds)"
JOB
else
for s in 07 06 08; do D=/var/tmp/thsxw_mtr_womd${s}_133_curves_20261212
  [ "$(sha256sum < "$D/tools/noise_curve.py" | cut -d' ' -f1)" = 589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18 ]
  [ "$(sha256sum < "$D/tools/noise_reg.py" | cut -d' ' -f1)" = 4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89 ]
  [ ! -e "$D/tools/noise_share.py" ]; cp noise_share.py "$D/tools/"; echo "FOLDER_OK $s"; done
NT=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/nas_write_test_20261212
K="-n -i /home/thsxw/.ssh/id_pull139 -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139"
cat > check_job.sh <<JOB
export OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
echo "JOB_START \$(date -Iseconds)"; cd $PKG
bash rehearse_share_queue_r1.sh $PKG $PKG/rehearsal_queue_01
echo "QUEUE_REHEARSAL_END \$(date -Iseconds)"
for k in 1 2 3 4 5 5 6; do r=\$(ssh $K thsxw@10.4.42.139 "bash $C139/claim_r1.sh 133-\$k 133 all $TS"); echo "T133 \$k \$r"; sleep 2; done
for s in 07 06 08; do bash rehearse_share_driver_r1.sh $PKG /var/tmp/thsxw_mtr_womd\${s}_133_curves_20261212 \$s $NT/rehearsal_share_s\$s; echo "DRIVER_END \$s \$(date -Iseconds)"; done
for i in \$(seq 1 360); do grep -q '^TEST_EXIT' nas_test/job.log && break; sleep 10; done; tail -n 2 nas_test/job.log
D=/var/tmp/thsxw_mtr_womd07_133_curves_20261212; cd \$D
export PYTHONPATH="\$D/shared/code/derived:\$D/shared/repos/MetaDrive:\$D/shared/repos/ScenarioNet:\$D/tools" CURVE_SEED=07 CUDA_VISIBLE_DEVICES= CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
echo "WRITE2_START \$(date -Iseconds)"
runtime/bin/python -B $PKG/nas_write_test_r2.py /var/tmp/thsxw_mtr_womd07_133_20261211/noise_void_float32_20261212/seg_3000_3750 $NT/seg_3000_3750_r2 $PKG/nas_test/ledgers_r2 2>&1 | grep -v Warning
echo "JOB_DONE \$(date -Iseconds)"
JOB
fi
nohup setsid nice -n 19 bash "$PKG/check_job.sh" > "$PKG/check_job.log" 2>&1 < /dev/null &
echo INSTALL_SHARE_END
