# CL447 supplement 12: listing and evidence as tar.gz base64 on stdout; read-only (nothing written on 142)
nvidia-smi -L 1>&2
R=/tmp3/thsxw_wf/cl447_b142
P=mnt_disk1/thsxw/cl447_wayformer_h5
cd $R
find $R -xdev -printf '%y\t%s\t%b\t%TY-%Tm-%TdT%TH:%TM\t%p\n' | LC_ALL=C sort -t "$(printf '\t')" -k5 | gzip -n | base64 -w0 | sed 's/^/LISTING /'
echo
( cd runs/s12 && sha256sum out/* run.sh sha_before sha_after rc stdout stderr ) 1>&2
( cd $P/h5/train-s02-batch-0001-wayformer-full-a2 && sha256sum * ) 1>&2
( cd /tmp3/thsxw_wf/data/train-s02-batch-0001-wayformer-full-a2 && sha256sum 0.h5 provenance.jsonl ) 1>&2
tar --sort=name --exclude='*.h5' -czf - NOT_FOR_TRAINING.txt tools runs $P/code $P/inputs $P/runtime $P/h5 | base64 -w0 | sed 's/^/EVIDENCE /'
echo
