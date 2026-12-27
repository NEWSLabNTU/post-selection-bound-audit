nvidia-smi -L >/dev/null
umask 077
cat > /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_3a9a11d5.in.$$ <<'JSONEND'
{"pair_sha256": "ddfc0825a2a519ffd9f98a4b53e12dc261c8346ba066cdb8fceb7e20cfbc58bf", "permit_pins": {"142": "d6e6dce4ee7ba79b795ea4815b1f0aaf2c080dbb73ad6b49d8177a0e7ff15ab1", "241": "3a4a6a16b1caebc1c444bd4ef2899907712ee2d8b425cb13b4d819ad6f8d5fb4"}, "public": {"142": {"host": 142, "keys": "29c017b99377de876884a2951483a96068e89b40bf754d4f6762de62b10b8c0951a03efbf351c7880b76524e84f4347b71cb17247318cd05c62a257f10f949ce", "spec_sha256": "9201b9ac307f7f1eaa3a762b798c46a7ff893b9a3b72b084eb35de75b9329b01"}, "241": {"host": 241, "keys": "2c629762399971ad4355d995bc6cef3f64f95cd23eaad7f3298e340cd1ff1c0d51ebf1c54d22c093684c79ef1f280a563541cd2514e14744c474a88897676d69", "spec_sha256": "9201b9ac307f7f1eaa3a762b798c46a7ff893b9a3b72b084eb35de75b9329b01"}}, "stage": "project"}
JSONEND
if mkdir /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_3a9a11d5 2>/dev/null; then
  mv /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_3a9a11d5.in.$$ /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_3a9a11d5/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_01/service/cards.py go project /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_3a9a11d5/in.json > /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_3a9a11d5/part 2>&1; mv /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_3a9a11d5/part /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_3a9a11d5/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_3a9a11d5/out ] && break; sleep 0.25; done
if [ -f /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_3a9a11d5/out ]; then tail -n 12 /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_3a9a11d5/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
