nvidia-smi -L >/dev/null
umask 077
cat > /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261006_fdc820fe.in.$$ <<'JSONEND'
null
JSONEND
if mkdir /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261006_fdc820fe 2>/dev/null; then
  mv /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261006_fdc820fe.in.$$ /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261006_fdc820fe/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206/service/cards.py source s20261006 a7e1d0146b90a09451fa296e03be088eec17df713181c5118cbee4b0d01d3336 1798199255040740800 > /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261006_fdc820fe/part 2>&1; mv /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261006_fdc820fe/part /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261006_fdc820fe/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261006_fdc820fe/out ] && break; sleep 0.25; done
if [ -f /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261006_fdc820fe/out ]; then tail -n 12 /tmp3/thsxw_wf/wf1206/service/ex/job_source_s20261006_fdc820fe/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
