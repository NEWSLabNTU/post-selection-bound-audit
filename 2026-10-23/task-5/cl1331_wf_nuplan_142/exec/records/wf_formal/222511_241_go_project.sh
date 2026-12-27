nvidia-smi -L >/dev/null
umask 077
cat > /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_project_6ecf02c3.in.$$ <<'JSONEND'
{"pair_sha256": "2b4d513a7ea7f0ddf28df0d5d8b7ecc6b742163aa12293efb9abcd0c805cc0a0", "permit_pins": {"142": "932a2b61926f3f2735e4b8582f26e1875613a4205b9f88f11603e54edeea9f1b", "241": "30063de06bfefe1c35bf52f2853a20232be029acc7e575df5866cc4a6492f791"}, "public": {"142": {"host": 142, "keys": "84b7eb8faa5b80466aed04e08ee96b0bc14aee9f86a01490686c0fe8590f4769d752f1888c24d4ae5b9ac2ab138f0748fea8bc0d24edd0263041e601434f3e63", "spec_sha256": "b915cb5afdd06d7bbc35d4561fa82cac39c98b847189ba973f380037d8edadca"}, "241": {"host": 241, "keys": "3e5a1e34dc762080b3244e6bb504787587e67f5c1ddb88577eeae525f4a7535607acb2aee0f64190e9028755596ee2d7e392b6462c2ae434359fd8bfc6f43c74", "spec_sha256": "b915cb5afdd06d7bbc35d4561fa82cac39c98b847189ba973f380037d8edadca"}}, "stage": "project"}
JSONEND
if mkdir /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_project_6ecf02c3 2>/dev/null; then
  mv /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_project_6ecf02c3.in.$$ /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_project_6ecf02c3/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_241_a01/service/cards.py go project /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_project_6ecf02c3/in.json > /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_project_6ecf02c3/part 2>&1; mv /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_project_6ecf02c3/part /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_project_6ecf02c3/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_project_6ecf02c3/out ] && break; sleep 0.25; done
if [ -f /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_project_6ecf02c3/out ]; then tail -n 12 /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_project_6ecf02c3/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
