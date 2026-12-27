# CL1017-16: start one program in a new detached tmux session (made by make_s16.py).
# Usage: bash -s -- <session> <program dir> <program> <config> <log>
# Refused if the session exists or the log exists. The program runs as: python3 -B <dir>/<program> <dir>/<config>.
# Prints tmux ls and the log head after 4 s. Sends no signal.
set -eu
s=$1; d=$2; prog=$3; cfg=$4; log=$5
echo "NOW $(date -Is)"
if tmux has-session -t "$s" 2>/dev/null; then echo "REFUSED: tmux session $s exists"; exit 1; fi
if test -e "$log"; then echo "REFUSED: log $log exists"; exit 1; fi
tmux new-session -d -s "$s" "python3 -B $d/$prog $d/$cfg"
sleep 4
tmux ls 2>&1 | grep -F "$s" || echo "SESSION $s not listed (ended already?)"
echo "--- log head"; head -5 "$log" 2>&1 | cut -c1-400
