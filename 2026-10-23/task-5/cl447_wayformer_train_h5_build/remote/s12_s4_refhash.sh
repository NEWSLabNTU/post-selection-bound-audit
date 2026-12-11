# CL447 supplement 12: re-hash of the reference product after the read-only run (nothing written)
nvidia-smi -L
cd /tmp3/thsxw_wf/data/train-s02-batch-0001-wayformer-full-a2
date -Iseconds
sha256sum provenance.jsonl file_list.pkl
timeout 280 nice -n 19 sha256sum 0.h5
echo rc=$?
date -Iseconds
