#!/usr/bin/env bash
# CL447 watch v8: the only way v8 is started.  It starts nothing unless the release said READY for exactly these bytes.
# argv: <cl447 dir> <release output .txt> <release.sha256 of that run>
# The last line "exit <n>" is the watch's exit code, as with v7.  Refusal: exit 8.
set -u -C
B=${1:?}; REL=${2:?}; LIST=${3:?}
cd "$B" || { echo "START_REFUSED no directory"; exit 8; }
[ -f "$REL" ] && [ -f "$LIST" ] || { echo "START_REFUSED no release record"; exit 8; }
[ "$(tr -d '\r' < "$REL" | tail -1)" = "RELEASE READY_TO_START" ] || { echo "START_REFUSED the release is not READY"; exit 8; }
for f in records/watch_0019/watch_ack_v4.txt remote/watch_v3g_v8.sh; do
  grep -qF " *$f" "$LIST" || { echo "START_REFUSED $f is not in the release list"; exit 8; }
  h=$(grep -F " *$f" "$LIST" | cut -d' ' -f1)
  tr -d '\r' < "$REL" | grep -qxF "$h *$f" || { echo "START_REFUSED the list is not the one the release printed"; exit 8; }
done
sha256sum -c --quiet "$LIST" || { echo "START_REFUSED bytes differ from the release"; exit 8; }
bash "$B/remote/watch_v3g_v8.sh"
echo "exit $?"
