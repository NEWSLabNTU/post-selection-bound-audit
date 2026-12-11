date -Ins; cat /proc/loadavg
W=/home/thsxw/cl131/cl307_womd_recompute/rehearsal/work_v2; U=$(cat $W/STAND-IN_unit_name.txt)
export XDG_RUNTIME_DIR=/run/user/$(id -u)
cat /sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/app.slice/$U.service/memory.peak 2>/dev/null
tail -n 25 $W/artifacts/STAND-IN_supervisor.log | cut -c1-400
echo ===; tail -n 15 $W/artifacts/STAND-IN_adjudicator.log | cut -c1-300
echo ===; cat $W/STAND-IN_sup_stderr.txt | tail -5; ls $W/artifacts
