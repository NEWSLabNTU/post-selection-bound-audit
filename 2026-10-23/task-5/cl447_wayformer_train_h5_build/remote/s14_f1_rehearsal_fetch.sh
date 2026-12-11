# CL447 supplement 14: fetch the rehearsal's small outputs (substitute train data); read-only
nvidia-smi -L 1>&2
R=/mnt/evo/thsxw/cl447_s14_rehearsal
cd $R
du -sb $R 1>&2
tar --sort=name --exclude='*/0.h5' --exclude='*.pkl' --exclude='native.log' --exclude='provenance.jsonl' --exclude='scenes' --exclude='work' --exclude='w0' -czf - log substitute.json pipe self negative ab_new/plan.json ab_old/plan.json ab_new/h5/*/build_receipt.json ab_old/h5/*/build_receipt.json | base64 -w0
echo
