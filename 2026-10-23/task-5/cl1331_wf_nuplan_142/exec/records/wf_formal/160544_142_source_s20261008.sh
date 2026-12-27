nvidia-smi -L >/dev/null
umask 077
cat > /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261008_465d3323.in.$$ <<'JSONEND'
null
JSONEND
if mkdir /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261008_465d3323 2>/dev/null; then
  mv /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261008_465d3323.in.$$ /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261008_465d3323/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206/service/cards.py source s20261008 f4369e4602cfb26e67db6a1bccf013a4287582a3147fded7d95e714f9af6b1fc 1798207544220092800 > /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261008_465d3323/part 2>&1; mv /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261008_465d3323/part /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261008_465d3323/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261008_465d3323/out ] && break; sleep 0.25; done
if [ -f /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261008_465d3323/out ]; then tail -n 12 /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261008_465d3323/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
