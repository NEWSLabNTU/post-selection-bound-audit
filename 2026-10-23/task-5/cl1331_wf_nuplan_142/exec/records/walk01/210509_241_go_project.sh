nvidia-smi -L >/dev/null
umask 077
cat > /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_b4d4801c.in.$$ <<'JSONEND'
{"pair_sha256": "436681ad6c857655d22e51cca34cfab522c481fcebe4a8327f0eba657a88c80b", "permit_pins": {"142": "d6e6dce4ee7ba79b795ea4815b1f0aaf2c080dbb73ad6b49d8177a0e7ff15ab1", "241": "3a4a6a16b1caebc1c444bd4ef2899907712ee2d8b425cb13b4d819ad6f8d5fb4"}, "public": {"142": {"host": 142, "keys": "1f3abc6bd528dec55779f1dbce3619b1377721955811c3d38adb85e803f0bc464c5119a5e64e2977691e660bbc00ee3ac9a524e35502e549322dae7e974f8e9f", "spec_sha256": "217e2b6983480b1b93bbc596d1f0256a3cd033924e0a9de3237a5e49fcaa92ac"}, "241": {"host": 241, "keys": "a3ace1766f2038bf5df4365829911756d91b802471b34dfd167a7f3b31733276580232036d87b69df99efeeca9b50b1a3df6243ee2c54b1b844e423a3d71fe9f", "spec_sha256": "217e2b6983480b1b93bbc596d1f0256a3cd033924e0a9de3237a5e49fcaa92ac"}}, "stage": "project"}
JSONEND
if mkdir /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_b4d4801c 2>/dev/null; then
  mv /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_b4d4801c.in.$$ /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_b4d4801c/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_01/service/cards.py go project /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_b4d4801c/in.json > /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_b4d4801c/part 2>&1; mv /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_b4d4801c/part /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_b4d4801c/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_b4d4801c/out ] && break; sleep 0.25; done
if [ -f /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_b4d4801c/out ]; then tail -n 12 /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_go_project_b4d4801c/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
