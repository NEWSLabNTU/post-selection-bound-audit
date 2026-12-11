nvidia-smi
# CL992-S3 phase A step 1, 142, read-only: system state, processes, formal tree top level, baseline config.
# Listings pass through NAMEFILT so that protected names (truth/sealed/... and *_s, <digit>s) are never printed.
NAMEFILT='truth|sealed|confirmation|judgement|_s$|_s/|[0-9]s'
echo "=== date"; date -Iseconds
echo "=== nproc"; nproc; uptime
echo "=== df -B1"; df -B1
echo "=== free -b"; free -b
echo "=== gpu"; nvidia-smi -L
nvidia-smi --query-compute-apps=pid,process_name,used_memory,gpu_uuid --format=csv
echo "=== ps -u thsxw"; ps -u thsxw -o pid,ppid,rss,pcpu,etimes,nlwp,stat,args --sort=pid | cut -c1-700
echo "=== ps all users top 40 by cpu (comm only)"; ps -eo pid,user,rss,pcpu,etimes,comm --sort=-pcpu | head -40
echo "=== new dir must not exist"; ls -ld /tmp3/thsxw_wf/womd_v1 2>&1; echo "ls_rc=$?"
echo "=== formal_v3_2 top"; ls -la /tmp3/thsxw_wf/formal_v3_2 | grep -v -i -E "$NAMEFILT"
echo "=== formal_v3_2/configs"; ls -la /tmp3/thsxw_wf/formal_v3_2/configs | grep -v -i -E "$NAMEFILT"
echo "=== baseline config sha256"; sha256sum /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json
echo "=== baseline config bytes"; wc -c /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json
echo "=== baseline config text BEGIN"; cat /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json; echo; echo "=== baseline config text END"
echo "=== cl464 top"; ls -la /home/thsxw/cl464 | grep -v -i -E "$NAMEFILT"
echo "=== cl464/src"; ls -la /home/thsxw/cl464/src | grep -v -i -E "$NAMEFILT"
echo "=== venv python"; /home/thsxw/cl464/venv310/bin/python -V; ls -la /home/thsxw/cl464/venv310/bin/python*
echo "=== date end"; date -Iseconds
