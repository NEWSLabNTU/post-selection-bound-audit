#!/bin/bash
# CL v0.98 (as CL v0.97, unchanged): run one command with a private, RAM-only /tmp, as a non-root uid, so that fixtures (chmod 0, UNIX socket,
# symlinks) write nothing to any disk location outside cl98_server_test_d0_tools.  The tmpfs is mounted over /tmp inside a private mount
# namespace: the machine's real /tmp is not touched, and everything in the tmpfs disappears when the namespaces exit.
# A private PID namespace with its own /proc keeps the real-/proc fixtures apart from whatever else runs in this WSL, in both directions.
# usage (from WSL): wsl_private_tmpfs.sh <command> [args...]
set -u
exec unshare --user --map-root-user --mount --pid --fork --mount-proc bash -c '
  mount -t tmpfs -o size=1g,mode=0755 tmpfs /tmp || exit 91
  exec unshare --user --map-user=1000 env TMPDIR=/tmp "$@"
' _ "$@"
