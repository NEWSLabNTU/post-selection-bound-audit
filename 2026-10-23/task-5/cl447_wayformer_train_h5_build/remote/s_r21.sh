# CL447 read-only: worker visibility and their owner/rss as seen from the host
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
ps -eo pid,user,uid,rss,etime,args | grep -E "run_full_wayformer|expected_set.py|wf_xcheck|verify_full_h5_wf|corrected_target_gate" | grep -v grep | cut -c1-170
for p in $(pgrep -f "run_full_wayformer|expected_set.py|wf_xcheck|corrected_target_gate"); do echo "$p $(stat -c %U /proc/$p) $(grep -E 'VmRSS|RssFile|RssAnon' /proc/$p/status | tr -s ' ' | tr '\n' ' ')"; done
for c in /sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/app.slice/h5-*.scope; do echo "$c $(cat $c/memory.current) $(grep -E '^(anon|file) ' $c/memory.stat | tr '\n' ' ')"; done
