# GPU0 of 241, in tmux, one program on the card at a time: the bitwise check of the card (no row), then the measurement for the last batches. No labels, deletes nothing, no signal.
set -u; umask 077; P=$(cd "$(dirname "$0")" && pwd); echo "JOB_START $(date -Iseconds)"
/usr/bin/python3 -I -B "$P/pkg/pos_queue.py" "$P/pkg/CONFIG_POS06.json" check; echo "JOB_CHECK_RC $? $(date -Iseconds)"
/usr/bin/python3 -I -B "$P/launch_pad.py" "$P"; echo "JOB_END $? $(date -Iseconds)"
