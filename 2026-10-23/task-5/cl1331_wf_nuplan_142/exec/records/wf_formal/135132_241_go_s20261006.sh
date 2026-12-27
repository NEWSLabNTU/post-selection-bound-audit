nvidia-smi -L >/dev/null
umask 077
cat > /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261006_2a7ec5a4.in.$$ <<'JSONEND'
{"pair_sha256": "f7a6daf1b3874a0cf4aefc3955b36cd8d270a70c948d6dbfab68fbb2ef1a66d6", "permit_pins": {"142": "a314c2d24d017f5871aa956880b34b1e126cbdd263b6f0fdc9212b18e592ff94", "241": "0dd0cd8d84c2e118d2b9105cc717f09dc31e4ef84bcc42a8d9376ce5b33d016a"}, "public": {"142": {"host": 142, "keys": "d13cfb845a3d24b5bae43c6c55e2621df23a7e6dd652d7a72e86e3287031d42fd7e7b127c5912e6ea2ddb41f05737bc38e23ac3bc20958318cda73321f1e6eb2", "spec_sha256": "f5ed7b630cfe631754010e58fe322308db2d468ce859133577bd6b23a618a7a2"}, "241": {"host": 241, "keys": "506ef9ef332085b9694dbb08fe853381502d27da42e3296030c04a21e90503741cbfa6c7e50850ab50afd2e1d71f8598bdd9a6436d4f7846bda3cb88b465c548", "spec_sha256": "f5ed7b630cfe631754010e58fe322308db2d468ce859133577bd6b23a618a7a2"}}, "stage": "s20261006"}
JSONEND
if mkdir /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261006_2a7ec5a4 2>/dev/null; then
  mv /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261006_2a7ec5a4.in.$$ /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261006_2a7ec5a4/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_241_a01/service/cards.py go s20261006 /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261006_2a7ec5a4/in.json > /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261006_2a7ec5a4/part 2>&1; mv /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261006_2a7ec5a4/part /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261006_2a7ec5a4/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261006_2a7ec5a4/out ] && break; sleep 0.25; done
if [ -f /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261006_2a7ec5a4/out ]; then tail -n 12 /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261006_2a7ec5a4/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
