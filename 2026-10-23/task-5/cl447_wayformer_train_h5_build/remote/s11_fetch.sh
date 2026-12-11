# CL447 supplement 11: fetch the first raw outputs of the DIFFERENT comparison; mark our 142 product (a new file outside the product)
nvidia-smi -L 1>&2
R=/tmp3/thsxw_wf/cl447_b142
P=mnt_disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2
[ -e $R/NOT_FOR_TRAINING.txt ] || printf 'CL447 supplement 11: the batch 0001 build under this directory was found DIFFERENT from the 243 product (runs/eq0001/compare_v1.json, %s). Not for training; kept unchanged for the reviewer.\n' "$(date -Iseconds)" > $R/NOT_FOR_TRAINING.txt
cd $R
( cd runs/eq0001 && sha256sum compare_v1.json compare.stdout compare.stderr compare.rc ) 1>&2
tar --sort=name -czf - tools NOT_FOR_TRAINING.txt runs/eq0001 runs/code3.sha256 runs/inputs_0001.sha256 runs/xfer_0001.cbytes runs/test_compare_v1/*.out.json \
  $P/gate_report.json $P/supervisor_receipt.json $P/writer_identity.json $P/checker_plan.json $P/checker.stderr \
  mnt_disk1/thsxw/cl447_wayformer_h5/runtime/train-s02-batch-0001/attempt-2/plan_write.json | base64 -w0
echo
