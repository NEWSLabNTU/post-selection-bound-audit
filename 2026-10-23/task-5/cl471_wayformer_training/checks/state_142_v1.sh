# CL471 read-only state of 142 (resume check, 2026-11-22). Writes nothing on the server.
nvidia-smi
echo "=== time"; date -Iseconds; uptime
echo "=== compute apps"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,etime=,comm= -p $p; done
echo "=== our processes"
pgrep -fa '[f]ormal_daemon|[r]epack_daemon|[t]rain_entry|[r]epack_h5|[v]erify_repack' | cut -c1-200
echo "=== deployed SHAs"
cd /home/thsxw/wf_train
sha256sum tools/formal_daemon.py tools/make_config.py tools/make_frozen.py entry/*.py GATES_PASSED.json /tmp3/thsxw_wf/cl471/code/repack_daemon.sh
echo "=== daemon state"; cat daemon_state.json; echo
tail -n 4 logs/formal_daemon.log
echo "=== data markers"
echo "verified=$(ls /tmp3/thsxw_wf/xfer/markers/ | wc -l) ok=$(ls /tmp3/thsxw_wf/repack/markers/ | grep -c '\.ok$')"
ls /tmp3/thsxw_wf/repack/markers/
echo "sums=$(test -e /tmp3/thsxw_wf/repack/lzf/SHA256SUMS_LZF.txt && echo yes || echo no)"
echo "=== train root"; ls -la /tmp3/thsxw_wf/train 2>&1
df -B1 /tmp3 /home
