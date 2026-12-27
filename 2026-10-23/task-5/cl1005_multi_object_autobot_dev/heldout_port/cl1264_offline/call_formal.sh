#!/bin/bash
# One start of the held-out multi-object label process on server 241.  usage: RELEASE_PATH RELEASE_SHA256 START_LINE_SHA256
# the formal and the rehearsal callers differ in the four lines between the marks and nowhere else.
# Offline review copy. CLI supplies neither a verified bundle nor a trusted site context.
echo "NOT STARTED: authenticated bootstrap unavailable"
exit 3
# ---- literals
MODE=real
CONFIG=/home/thsxw/cl131/cl1005_multiobj/heldout/cfg/label_real.json
CONFIG_SHA=fa681d7dba1b69933c48f9a70aaaa9f4ac1c6acc3bc445fed809f2ae611c0010
RUN_DIR=/home/thsxw/cl131/cl1005_multiobj/heldout/formal
# ---- end of literals
COMMON=/home/thsxw/cl131/cl1005_multiobj/heldout/launch/ho_start_common.sh
[ "$(sha256sum "$COMMON" 2>/dev/null | cut -c1-64)" = 9703640c4de1aaef0c007a66c4c7321acd96ac41b126aeb467a563b125b218ce ] || { echo "NOT STARTED: common file absent or digest differs"; exit 3; }
. "$COMMON" || { echo "NOT STARTED: common file did not load"; exit 3; }
wmo_begin "$@"
. /home/thsxw/cl131/cl1005_multiobj/heldout/v2/env.sh || wmo_no "environment script failed"
cd /home/thsxw/cl131/cl1005_multiobj/heldout/v2 || wmo_no "work folder"
[ "$(command -v python)" = /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python ] || wmo_no "another interpreter: $(command -v python)"
[ "$(sha256sum ho_label.py | cut -c1-64)" = "$PARENT_SHA" ] || wmo_no "parent digest differs"
wmo_before
wmo_gate
setsid ionice -c2 -n7 nice -n 19 python -B ho_label.py --mode "$MODE" \
  --config "$CONFIG" \
  --config-sha "$CONFIG_SHA" \
  --root "$ROOT" \
  --release "$REL" --release-sha "$REL_SHA" --shared-line "$LINE_SHA" < /dev/null > "$EV/stdout.log" 2>> "$EV/stderr.log" &
wmo_watch $!
