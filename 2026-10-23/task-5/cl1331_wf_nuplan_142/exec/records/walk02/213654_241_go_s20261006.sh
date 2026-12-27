nvidia-smi -L >/dev/null
umask 077
cat > /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261006_16d249af.in.$$ <<'JSONEND'
{"pair_sha256": "b54788ec943ae1c87258d3a199c0a6a3fc3dd4a983b9bd6e0d4b2ea6ff2e589c", "permit_pins": {"142": "57c531d9338062c7289de6dedb10690275e1da3ab672571ec370c7b5ee85e2e8", "241": "40fe2c9f402457143c4684db2311c5d57ad5066c7759d6c0a5589d532a2d9db0"}, "public": {"142": {"host": 142, "keys": "0a707263f9bb3d6fdde4b18951c00261195a4d03087ddf6c3d0cde057953da7a7e850a5cbbd27de2c7bffca96e997b63ab2fe86960a9a9d3e38426f36e9a6b34", "spec_sha256": "bc0d88f8926203f8e24e9fa42e64e28efb3d678aeb3bf3774f51b608408d0105"}, "241": {"host": 241, "keys": "d3cd1284b49d89c5a0bf74af3796f22cd7782a0b437e503f1796f86c858c620b888c0c99e310c7e4aad0f8781069567904a5bd864b5cb3b308c479d7cc62d3f2", "spec_sha256": "bc0d88f8926203f8e24e9fa42e64e28efb3d678aeb3bf3774f51b608408d0105"}}, "stage": "s20261006"}
JSONEND
if mkdir /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261006_16d249af 2>/dev/null; then
  mv /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261006_16d249af.in.$$ /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261006_16d249af/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_02/service/cards.py go s20261006 /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261006_16d249af/in.json > /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261006_16d249af/part 2>&1; mv /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261006_16d249af/part /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261006_16d249af/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261006_16d249af/out ] && break; sleep 0.25; done
if [ -f /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261006_16d249af/out ]; then tail -n 12 /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261006_16d249af/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
