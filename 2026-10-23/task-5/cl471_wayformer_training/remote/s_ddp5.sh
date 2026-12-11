nvidia-smi -L >/dev/null
cd /home/thsxw/wf_train
sha256sum tools/formal_daemon.py tools/make_config.py
pgrep -fa "[t]ools/formal_daemon.py" && { echo "daemon already running"; exit 3; }
/home/thsxw/cl464/venv310/bin/python -c "import json;d=json.load(open(\"daemon_state.json\"));print(\"runs\",len(d[\"runs\"]),\"prepared\",d[\"prepared\"])"
pgrep -fc "[t]rain_entry.py" || true
echo "--- restarted after CL471 supplement 03 DDP test (decision: keep one seed per card) $(date -Iseconds)" >> logs/formal_daemon.log
nohup setsid /home/thsxw/cl464/venv310/bin/python -B tools/formal_daemon.py >> logs/formal_daemon.log 2>&1 < /dev/null &
sleep 8; tail -3 logs/formal_daemon.log; pgrep -fa "[t]ools/formal_daemon.py" | cut -c1-90; ls /tmp3/thsxw_wf/repack/markers/ | tr "\n" " "
