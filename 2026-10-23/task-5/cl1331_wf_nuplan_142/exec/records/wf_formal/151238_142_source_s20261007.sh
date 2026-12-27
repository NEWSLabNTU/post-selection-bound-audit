nvidia-smi -L >/dev/null
umask 077
cat > /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261007_3ae98625.in.$$ <<'JSONEND'
null
JSONEND
if mkdir /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261007_3ae98625 2>/dev/null; then
  mv /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261007_3ae98625.in.$$ /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261007_3ae98625/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206/service/cards.py source s20261007 1f4249ab7e42b1f7d61a263a24b5bfeaaf7fb804a73aac4b6c5af6c42d2e7529 1798204274664392900 > /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261007_3ae98625/part 2>&1; mv /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261007_3ae98625/part /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261007_3ae98625/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261007_3ae98625/out ] && break; sleep 0.25; done
if [ -f /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261007_3ae98625/out ]; then tail -n 12 /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261007_3ae98625/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
