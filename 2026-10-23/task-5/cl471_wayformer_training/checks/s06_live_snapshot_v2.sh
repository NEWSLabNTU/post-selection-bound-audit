# CL471 supplement 06: read-only snapshot around the candidates' rehearsal.
# Scope, fixed before that run: everything the start step or the daemon could write live (W, the write domain, the log directory, processes).
# Not in scope: repack/ and xfer/ under /tmp3, which the transfer and repack loops change by design while batch 0013 arrives.
nvidia-smi -L >/dev/null
W=/home/thsxw/wf_train; T=/tmp3/thsxw_wf
echo "SNAPSHOT"
find $W -printf '%p %y %s %T@\n' | LC_ALL=C sort
find $W -type f \( -path "$W/tools/*" -o -path "$W/entry/*" -o -path "$W/frozen/*" -o -name daemon_state.json -o -name GATES_PASSED.json \) -print0 | LC_ALL=C sort -z | xargs -0 sha256sum
for p in $T/train $T/formal_logs; do if [ -e $p ] || [ -L $p ]; then echo "present $p"; else echo "absent $p"; fi; done
echo "formal daemons: $(pgrep -u thsxw -fc '[f]ormal_daemon[^ ]*[.]py')"
echo "train or launch: $(pgrep -u thsxw -fc '[t]rain_entry[.]py|[e]ntry_launcher[.]py')"
echo "END_SNAPSHOT"
