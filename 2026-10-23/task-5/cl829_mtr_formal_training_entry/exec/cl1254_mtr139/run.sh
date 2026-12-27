set -euCo pipefail
umask 077
trap 'rc=$?; echo "$(date -Is) $rc" > EXIT.txt' EXIT
sha256sum -c inputs.sha256 > deps.log
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=''
/usr/bin/nice -n 15 /usr/bin/python3 -IBu audit.py
sha256sum 0[78].* > outputs.sha256
