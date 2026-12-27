nvidia-smi -L >/dev/null
umask 077
cat > /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_c5256572.in.$$ <<'JSONEND'
null
JSONEND
if mkdir /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_c5256572 2>/dev/null; then
  mv /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_c5256572.in.$$ /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_c5256572/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_01/service/cards.py source project 7499acd01e0100a2d2dd8e5b179e1f275cc9cd9342149f9fecee0c32c0c2cff2 1797946527327120700 > /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_c5256572/part 2>&1; mv /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_c5256572/part /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_c5256572/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_c5256572/out ] && break; sleep 0.25; done
if [ -f /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_c5256572/out ]; then tail -n 12 /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_c5256572/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
