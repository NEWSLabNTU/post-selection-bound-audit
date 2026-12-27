nvidia-smi -L >/dev/null
umask 077
cat > /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_source_project_90a89481.in.$$ <<'JSONEND'
null
JSONEND
if mkdir /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_source_project_90a89481 2>/dev/null; then
  mv /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_source_project_90a89481.in.$$ /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_source_project_90a89481/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_03/service/cards.py source project fa5bda54ccf90a362d8c47daf19b8177cd5f9970bc6e8da4e827cf50a9d4e55a 1798228178748292000 > /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_source_project_90a89481/part 2>&1; mv /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_source_project_90a89481/part /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_source_project_90a89481/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_source_project_90a89481/out ] && break; sleep 0.25; done
if [ -f /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_source_project_90a89481/out ]; then tail -n 12 /home/thsxw/wf_nuplan_7b_walk_03/service/ex/job_source_project_90a89481/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
