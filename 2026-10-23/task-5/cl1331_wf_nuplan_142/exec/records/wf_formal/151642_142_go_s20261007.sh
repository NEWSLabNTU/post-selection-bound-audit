nvidia-smi -L >/dev/null
umask 077
cat > /tmp3/thsxw_wf/wf1206/service/ex/job_go_s20261007_f33f549d.in.$$ <<'JSONEND'
{"pair_sha256": "f03c8062d5d0b12bf16eed9bb098cf0126fc603de97ea519f462223159120854", "permit_pins": {"142": "ac63cba70772ad559f80c01f05b9b5cb614da5aa5c0cdbefd2197c3c632d5fcb", "241": "989e00fb20e6aaaec851c97777fb33d4833edc74c3d7236fa30be5241f68853d"}, "public": {"142": {"host": 142, "keys": "f09867dfe56d42bf880342e57adfdde6184d7ea667127b29076f6f6eba34233e5f16c260b654574da14249d36df1cb4fa7fcd47b4c3e9ad8ceefccdb8e2fd634", "spec_sha256": "29881c4fe625c9ba2c49ab26038ee4c745a49131322277d31ea7290b87940fbd"}, "241": {"host": 241, "keys": "c15a6efae04adc7ab5107160586e332b1eb0951d22d63ba3f2d6c1f92160c55ab280f9503a0216fc9a3b109564df4fc35f7e18c0a1629978673ea770c050fd86", "spec_sha256": "29881c4fe625c9ba2c49ab26038ee4c745a49131322277d31ea7290b87940fbd"}}, "stage": "s20261007"}
JSONEND
if mkdir /tmp3/thsxw_wf/wf1206/service/ex/job_go_s20261007_f33f549d 2>/dev/null; then
  mv /tmp3/thsxw_wf/wf1206/service/ex/job_go_s20261007_f33f549d.in.$$ /tmp3/thsxw_wf/wf1206/service/ex/job_go_s20261007_f33f549d/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206/service/cards.py go s20261007 /tmp3/thsxw_wf/wf1206/service/ex/job_go_s20261007_f33f549d/in.json > /tmp3/thsxw_wf/wf1206/service/ex/job_go_s20261007_f33f549d/part 2>&1; mv /tmp3/thsxw_wf/wf1206/service/ex/job_go_s20261007_f33f549d/part /tmp3/thsxw_wf/wf1206/service/ex/job_go_s20261007_f33f549d/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /tmp3/thsxw_wf/wf1206/service/ex/job_go_s20261007_f33f549d/out ] && break; sleep 0.25; done
if [ -f /tmp3/thsxw_wf/wf1206/service/ex/job_go_s20261007_f33f549d/out ]; then tail -n 12 /tmp3/thsxw_wf/wf1206/service/ex/job_go_s20261007_f33f549d/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
