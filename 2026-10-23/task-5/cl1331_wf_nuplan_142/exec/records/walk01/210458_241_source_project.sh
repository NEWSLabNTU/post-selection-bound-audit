nvidia-smi -L >/dev/null
umask 077
cat > /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_95175032.in.$$ <<'JSONEND'
null
JSONEND
if mkdir /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_95175032 2>/dev/null; then
  mv /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_95175032.in.$$ /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_95175032/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_01/service/cards.py source project b182c7a654d8843dfb26d98bfa38f97772e4ad33c22841767219079484d3643d 1797946498261353100 > /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_95175032/part 2>&1; mv /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_95175032/part /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_95175032/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_95175032/out ] && break; sleep 0.25; done
if [ -f /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_95175032/out ]; then tail -n 12 /home/thsxw/wf_nuplan_7b_walk_01/service/ex/job_source_project_95175032/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
