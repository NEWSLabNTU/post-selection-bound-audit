set -u
# CL429 step 1: nvidia-smi (look only), deploy to the new /home/thsxw/cl429_womd_train_tables (700), SHA checks,
# synthetic pass (four checks).  CPU only, nice 19, ionice idle.  The sealed RECORDS.npz is only stat-ed / hashed here.
date -Iseconds; hostname
nvidia-smi
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader,nounits
D=/home/thsxw/cl429_womd_train_tables
IN=/mnt/evo/thsxw/womd_train/cl268_trbias/stage2/sealed/RECORDS.npz
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $D && { echo "STOP: $D exists"; exit 3; }
stat -c '%a %U %s %y %n' $IN
umask 077
mkdir -m 700 $D && cd $D || exit 3
base64 -d > deploy.tar <<'B64EOF'
__B64__
B64EOF
got=$(sha256sum deploy.tar | cut -c1-64); echo "$got  deploy.tar"; [ "$got" = "__TARSHA__" ] || { echo "STOP: tar SHA"; exit 4; }
tar -xf deploy.tar --no-same-owner < /dev/null
cat > deploy.sha256 <<'SUMS'
__SUMS__
SUMS
sha256sum -c deploy.sha256 || { echo "STOP: file SHA"; exit 4; }
$PY -c "import sys, numpy; print(sys.version.split()[0], 'numpy', numpy.__version__)"
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd $D/code && nice -n 19 ionice -c3 $PY -B cl429_synth.py $D/synth < /dev/null > $D/synth_stdout.txt 2> $D/synth_stderr.txt; echo "synth rc $?"
cat $D/synth_stdout.txt; echo; echo "stderr bytes $(wc -c < $D/synth_stderr.txt)"; head -c 3000 $D/synth_stderr.txt
ls -la $D $D/code $D/synth
date -Iseconds
echo "=== end"
