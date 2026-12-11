set -u
date "+NOW %F %T"
pgrep -u thsxw -af "delta_wf_lock.py" | grep -v pgrep || echo "NO_LOCK_PROCESS"
ls -la --time-style=full-iso /home/thsxw/cl1001_delta_wf_lock_01/real_01
echo "== lock.rc"; cat /home/thsxw/cl1001_delta_wf_lock_01/real_01/lock.rc 2>/dev/null || echo "NO_RC"
echo "== lock.out"; cat /home/thsxw/cl1001_delta_wf_lock_01/real_01/lock.out 2>/dev/null || echo "NO_LOCK_OUT"
if [ -e /home/thsxw/cl1001_delta_wf_lock_01/real_01/DELTA_WF.json ]; then echo "== DELTA_WF.json"; cat /home/thsxw/cl1001_delta_wf_lock_01/real_01/DELTA_WF.json; echo; sha256sum /home/thsxw/cl1001_delta_wf_lock_01/real_01/DELTA_WF.json; else echo "NO_JSON"; fi
sha256sum /home/thsxw/cl1001_delta_wf_lock_01/exec/delta_wf_lock.py /home/thsxw/cl1001_delta_wf_lock_01/real_01/REAL_CONFIG.json
echo READ_END
