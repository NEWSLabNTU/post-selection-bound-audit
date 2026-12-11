# CL555: read-only confirmation (note 02 A) of the nvidia-smi queries the new probe would use.  Prints only.
nvidia-smi -L
nvidia-smi -i 0 --query-gpu=index,ecc.errors.uncorrected.volatile.total,ecc.errors.corrected.volatile.total,ecc.mode.current --format=csv,noheader,nounits; echo "rc=$?"
nvidia-smi -i 1 --query-gpu=index,ecc.errors.uncorrected.volatile.total,ecc.errors.corrected.volatile.total,ecc.mode.current --format=csv,noheader,nounits; echo "rc=$?"
/usr/bin/python3 -I -S -c 'import time; print("PY_EPOCH", time.time())'
echo END_ECC
