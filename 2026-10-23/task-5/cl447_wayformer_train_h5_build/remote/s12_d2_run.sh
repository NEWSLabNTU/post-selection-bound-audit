# CL447 supplement 12: one run of the frozen read-only characterisation
nvidia-smi
R=/tmp3/thsxw_wf/cl447_b142
(cd $R/tools/s12 && sha256sum -c FROZEN) || exit 3
O=$R/runs/s12
test -e $O && { echo exists; exit 4; }
mkdir $O
cat > $O/run.sh <<'IN'
R=/tmp3/thsxw_wf/cl447_b142
O=$R/runs/s12
date -Iseconds > $O/start
(cd $R/tools/s12 && sha256sum characterise_v1.py) > $O/sha_before
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
unshare --user --map-root-user --mount -- bash -c "mount -t tmpfs none /tmp; cd /tmp; HOME=/tmp MPLCONFIGDIR=/tmp exec nice -n 19 ionice -c2 -n7 /home/thsxw/cl464/venv310/bin/python -B $R/tools/s12/characterise_v1.py $R/mnt_disk1 /tmp3/thsxw_wf/data/train-s02-batch-0001-wayformer-full-a2 $R/runs/eq0001/compare_v1.json $R/runs/eq0001/reference_BATCH_RECEIPT.json $O/out" > $O/stdout 2> $O/stderr
echo $? > $O/rc
(cd $R/tools/s12 && sha256sum characterise_v1.py) > $O/sha_after
date -Iseconds > $O/end
IN
setsid nohup bash $O/run.sh < /dev/null > $O/shell.log 2>&1 &
echo "started pid=$!"
sleep 100
cat $O/start
ls -l $O $O/out
tail -c 1500 $O/stderr
cat $O/stdout
