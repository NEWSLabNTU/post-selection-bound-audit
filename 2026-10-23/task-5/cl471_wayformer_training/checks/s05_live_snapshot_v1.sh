# CL471 supplement 05: read-only snapshot of what the rehearsal must not change (run before and after, then compared).
nvidia-smi -L >/dev/null
echo "SNAPSHOT"
W=/home/thsxw/wf_train; T=/tmp3/thsxw_wf
find $W $T/repack/lzf $T/repack/markers $T/xfer/markers -printf '%p %y %s %T@\n' 2>/dev/null | LC_ALL=C sort
find $W -maxdepth 2 -type f \( -path "$W/tools/*" -o -path "$W/entry/*" -o -path "$W/frozen/*" -o -name daemon_state.json -o -name GATES_PASSED.json \) -print0 | LC_ALL=C sort -z | xargs -0 sha256sum
if [ -e $T/train ]; then echo "write domain: present"; else echo "write domain: absent"; fi
echo "formal daemons: $(pgrep -u thsxw -fc '[t]ools/formal_daemon')"
echo "END_SNAPSHOT"
