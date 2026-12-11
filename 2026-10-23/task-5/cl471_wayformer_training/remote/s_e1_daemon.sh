nvidia-smi
mkdir -p /tmp3/thsxw_wf/xfer/markers /tmp3/thsxw_wf/repack/markers /tmp3/thsxw_wf/cl471/code
# seed markers for the four batches already transferred (manifest matched) and repacked with 0 differences (CL465/supp02 logs)
echo 68d5506be8b0f8599f4ba39147af21482c061bb7969035aa5ed106111ddade56 > /tmp3/thsxw_wf/xfer/markers/train-s02-batch-0001-wayformer-full-a2.verified
echo a919a83dfc2146e16adfd052d707fc52899a37d6716ed14be6ec31214d66d208 > /tmp3/thsxw_wf/xfer/markers/train-s02-batch-0002-wayformer-full.verified
echo 9035386436179c738ecfbc125465130bf1893bac3f96a9b1b33d92a8f8afcada > /tmp3/thsxw_wf/xfer/markers/train-s02-batch-0003-wayformer-full.verified
echo 2687e27ffc32201050dc832023e3a99ba93fbd86ac4309c14ef98849740a170c > /tmp3/thsxw_wf/xfer/markers/train-s02-batch-0004-wayformer-full.verified
grep -h 'REPACK\|VERIFY' /tmp3/thsxw_wf/repack/logs/run_lzf.log > /tmp3/thsxw_wf/repack/markers/train-s02-batch-0001-wayformer-full-a2.ok
for p in train-s02-batch-0002-wayformer-full train-s02-batch-0003-wayformer-full train-s02-batch-0004-wayformer-full; do
  f=/tmp3/thsxw_wf/pilot3/repack_$p.log; grep -q "verify $p rc=0" $f && grep -q '"differences": 0' $f && grep -h 'REPACK\|VERIFY' $f > /tmp3/thsxw_wf/repack/markers/$p.ok
done
ls -la /tmp3/thsxw_wf/repack/markers/
