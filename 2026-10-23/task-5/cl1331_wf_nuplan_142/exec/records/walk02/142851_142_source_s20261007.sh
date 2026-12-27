nvidia-smi -L >/dev/null
umask 077
cat > /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261007_ee588ed5.in.$$ <<'JSONEND'
null
JSONEND
if mkdir /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261007_ee588ed5 2>/dev/null; then
  mv /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261007_ee588ed5.in.$$ /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261007_ee588ed5/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_02/service/cards.py source s20261007 d01ac80b06b6ebf24ab412042e3a87cec5fdd91568cf3ae4c1b6e82bd0ac5533 1798201731049159800 > /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261007_ee588ed5/part 2>&1; mv /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261007_ee588ed5/part /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261007_ee588ed5/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261007_ee588ed5/out ] && break; sleep 0.25; done
if [ -f /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261007_ee588ed5/out ]; then tail -n 12 /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261007_ee588ed5/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
