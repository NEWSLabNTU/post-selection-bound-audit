#!/bin/bash
# CL v0.90 P1 fix: run one command with a private, RAM-only /tmp, as a non-root uid, so that fixtures (chmod 0, FIFO, UNIX
# socket) write nothing to any disk location outside cl90_c2r_0001_readonly_check.  The tmpfs is mounted over /tmp inside a
# private mount namespace: the machine's real /tmp is not touched, and everything in the tmpfs disappears when the
# namespaces exit.  (A short path, because a UNIX socket path may not exceed 107 bytes.)
# usage (from WSL): wsl_private_tmpfs_fix1.sh <command> [args...]
set -u
exec unshare --user --map-root-user --mount bash -c '
  mount -t tmpfs -o size=1g,mode=0755 tmpfs /tmp || exit 91
  exec unshare --user --map-user=1000 env TMPDIR=/tmp "$@"
' _ "$@"
