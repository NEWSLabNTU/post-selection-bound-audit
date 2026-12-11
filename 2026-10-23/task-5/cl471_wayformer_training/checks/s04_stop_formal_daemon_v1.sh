# CL471 supplement 04: stop only our launch daemon, because a precondition is not enforced by code.
# Any guard that fails -> stop nothing and report.  Writes no file; changes no deployed file.
nvidia-smi -L >/dev/null
W=/home/thsxw/wf_train
date -Iseconds
n=$(pgrep -fc '[f]ormal_daemon[.]py')
[ "$n" = 1 ] || { echo "GUARD: expected one daemon, found $n"; exit 3; }
p=$(pgrep -f '[f]ormal_daemon[.]py')
[ "$(stat -c %U /proc/$p)" = thsxw ] || { echo "GUARD: pid $p is not ours"; exit 3; }
c=$(tr '\0' ' ' < /proc/$p/cmdline)
[ "$c" = "/home/thsxw/cl464/venv310/bin/python -B tools/formal_daemon.py " ] || { echo "GUARD: unexpected cmdline: $c"; exit 3; }
[ "$(readlink /proc/$p/cwd)" = "$W" ] || { echo "GUARD: unexpected cwd"; exit 3; }
[ "$(pgrep -fc '[t]rain_entry[.]py')" = 0 ] || { echo "GUARD: a training process exists"; exit 3; }
echo "stopping pid=$p cmdline=$c"
kill -TERM "$p"
for i in 1 2 3 4 5 6 7 8 9 10; do test -d /proc/$p || break; sleep 1; done
if test -d /proc/$p; then echo "RESULT still alive"; exit 4; fi
echo "RESULT stopped $(date -Iseconds)"
echo "formal_daemon_procs=$(pgrep -fc '[f]ormal_daemon[.]py') train_entry_procs=$(pgrep -fc '[t]rain_entry[.]py')"
echo "repack_daemon (must still run):"; pgrep -fa '[r]epack_daemon[.]sh' | cut -c1-100
sha256sum $W/tools/formal_daemon.py $W/daemon_state.json
test -e /tmp3/thsxw_wf/train && echo "train root exists" || echo "no train root"
echo "autostart:"; crontab -l 2>&1 | head -5
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
