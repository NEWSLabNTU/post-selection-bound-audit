# CL447 supplement 14: fetch receipts, counts and label-free lists of the real build and the self-check; read-only.
# Never fetched: 0.h5, file_list.pkl, native.log, provenance.jsonl (they stay on 241).
set -u
nvidia-smi -L 1>&2
T=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer
cd $T
date -Iseconds 1>&2
(cd code && sha256sum -c --quiet FROZEN) 1>&2 && echo FROZEN_OK 1>&2
P=real/h5/dev-v1-wayformer-full
ls -l $P 1>&2
du -sb $T real/h5 1>&2
df -B1 /mnt/evo | tail -1 1>&2
tar --sort=name -czf - records code/FROZEN real/plan.json real/accept.json real/ties.json real/inputs.json selfcheck/accept.json selfcheck/ties.json real/run selfcheck/run $P/build_receipt.json $P/writer_identity.json | base64 -w0
echo
