#!/usr/bin/env bash
# CL528 rehearsals: run one driver in an isolated world inside this PC's WSL.  Nothing here talks to 142.
# usage (inside WSL): bash checks/s11_ns_run_v1.sh NEW_DIR_NAME_UNDER_records DRIVER.py [args]
# The world is a new user, mount and pid namespace.  It sees none of WSL's other processes, has the user name thsxw (uid 0 of the namespace),
# its own tmpfs /home and /tmp3 at the real literal paths, a stub nvidia-smi, and this task's directory read-only at /pkg.  Output goes to /out.
set -u -o pipefail
H="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$H/records/$1"
shift
mkdir "$OUT" || { echo "the output directory exists: $OUT"; exit 2; }
exec unshare --user --map-root-user --mount --pid --fork --kill-child --mount-proc bash "$H/checks/s11_ns_world_v1.sh" "$H" "$OUT" "$@"
