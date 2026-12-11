# CL565 C: read-only confirmation (note 02 A) of the single ECC query probe v5.3 makes for both GPUs (no -i).  Prints only.
nvidia-smi --query-gpu=index,ecc.errors.uncorrected.volatile.total,ecc.errors.corrected.volatile.total,ecc.mode.current --format=csv,noheader,nounits; echo "rc=$?"
echo END_ECC2
