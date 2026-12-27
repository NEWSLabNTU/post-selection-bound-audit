nvidia-smi -L >/dev/null
umask 077
cat > /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261006_1d1ba248.in.$$ <<'JSONEND'
null
JSONEND
if mkdir /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261006_1d1ba248 2>/dev/null; then
  mv /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261006_1d1ba248.in.$$ /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261006_1d1ba248/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_02/service/cards.py source s20261006 bf384caf24714a2a9f3a1d8d62859299fd26ab71c16d7e09af6068adb458b685 1797968206380921600 > /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261006_1d1ba248/part 2>&1; mv /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261006_1d1ba248/part /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261006_1d1ba248/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261006_1d1ba248/out ] && break; sleep 0.25; done
if [ -f /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261006_1d1ba248/out ]; then tail -n 12 /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_source_s20261006_1d1ba248/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
