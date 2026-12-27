nvidia-smi -L >/dev/null
umask 077
cat > /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_source_project_6513df1f.in.$$ <<'JSONEND'
null
JSONEND
if mkdir /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_source_project_6513df1f 2>/dev/null; then
  mv /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_source_project_6513df1f.in.$$ /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_source_project_6513df1f/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_241_a01/service/cards.py source project fbef85ed02075e72fa92da29fc51f7931ddf543a88c7656f534222c8983c80ea 1797971101748382900 > /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_source_project_6513df1f/part 2>&1; mv /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_source_project_6513df1f/part /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_source_project_6513df1f/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_source_project_6513df1f/out ] && break; sleep 0.25; done
if [ -f /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_source_project_6513df1f/out ]; then tail -n 12 /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_source_project_6513df1f/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
