nvidia-smi -L >/dev/null
umask 077
cat > /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261008_f7c21ddb.in.$$ <<'JSONEND'
null
JSONEND
if mkdir /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261008_f7c21ddb 2>/dev/null; then
  mv /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261008_f7c21ddb.in.$$ /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261008_f7c21ddb/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_02/service/cards.py source s20261008 a8e2a659ea98fab298bcac9a309e98cf30b5816771a4b6d8a18465b0290579e5 1798204515652415700 > /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261008_f7c21ddb/part 2>&1; mv /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261008_f7c21ddb/part /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261008_f7c21ddb/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261008_f7c21ddb/out ] && break; sleep 0.25; done
if [ -f /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261008_f7c21ddb/out ]; then tail -n 12 /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261008_f7c21ddb/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
