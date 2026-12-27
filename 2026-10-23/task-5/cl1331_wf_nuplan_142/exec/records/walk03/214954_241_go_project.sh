nvidia-smi -L >/dev/null
umask 077
cat > /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_go_project_2a71a952.in.$$ <<'JSONEND'
{"pair_sha256": "60ba798528e72c579d2cf1a3f2d052ca86ec6430327cc4a167fda3b79d1c6c9b", "permit_pins": {"142": "d3871d01c91eb883846527d7515eb7c1179e2f31270b23e7974c778df8f193e9", "241": "b942fe746cec013aebb403f7aad00d9771c310c7b3d0e14aa1fadd31990711a5"}, "public": {"142": {"host": 142, "keys": "0e0d92984b176a3a8242aef554d20550871f3f56cca0c1346d31a7411b2f566c61d119755040dd07dbdc15e2ca21781fd45072abaa0c7d9dd7966333f23c7713", "spec_sha256": "0c6cf815986f5253cd3d28a2add6171d628b5c0a4a74ff530298f151fb9f5148"}, "241": {"host": 241, "keys": "cccb8f30e7449486076035b6998ee5ad903c423cfaf89bbd189f24d790ba0b295a0c99defa4fa65b666f51b90b66d701c479d694be625d4718f44eddce07c660", "spec_sha256": "0c6cf815986f5253cd3d28a2add6171d628b5c0a4a74ff530298f151fb9f5148"}}, "stage": "project"}
JSONEND
if mkdir /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_go_project_2a71a952 2>/dev/null; then
  mv /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_go_project_2a71a952.in.$$ /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_go_project_2a71a952/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_03/service/cards.py go project /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_go_project_2a71a952/in.json > /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_go_project_2a71a952/part 2>&1; mv /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_go_project_2a71a952/part /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_go_project_2a71a952/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_go_project_2a71a952/out ] && break; sleep 0.25; done
if [ -f /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_go_project_2a71a952/out ]; then tail -n 12 /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_go_project_2a71a952/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
