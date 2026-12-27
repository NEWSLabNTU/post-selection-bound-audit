# Rehearsal only: the session is opened on a terminal of pty_host.py instead of tmux.  T_READ and T_HOLD are set by the caller.
tmux() {
  [ "$1" = new-session ] || return 1
  setsid /usr/bin/python3 -I -S -B /home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05/pty_host.py "$T_READ" "$T_HOLD" "${RUN_DIR}_host.log" "${!#}" < /dev/null > /dev/null 2>&1 &
}
