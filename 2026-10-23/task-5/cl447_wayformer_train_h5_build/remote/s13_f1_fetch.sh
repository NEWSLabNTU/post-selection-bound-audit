# CL447 supplement 13: fetch the first raw outputs of the probe; read-only
nvidia-smi -L 1>&2
T=/mnt/evo/thsxw/cl447_s13
P=mnt_disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2
cd $T
(cd runs/eq0001 && sha256sum compare_v1.json compare.stdout compare.stderr compare.rc precheck.txt state) 1>&2
(cd tools && sha256sum -c FROZEN) 1>&2
du -sb $T 1>&2; df -B1 /mnt/evo | tail -1 1>&2; date -Iseconds 1>&2
tar --sort=name -czf - tools inputs runs/eq0001 $P/gate_report.json $P/supervisor_receipt.json $P/writer_identity.json $P/checker.stderr $P/provenance.jsonl | base64 -w0
echo
