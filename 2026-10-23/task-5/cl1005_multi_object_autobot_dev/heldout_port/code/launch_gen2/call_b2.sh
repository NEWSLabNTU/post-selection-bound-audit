#!/bin/bash
# One start of the held-out multi-object label process on server 241.  usage: RELEASE_PATH RELEASE_SHA256 START_LINE_SHA256
# the formal and the rehearsal callers differ in the four lines between the marks and nowhere else.
# ---- literals
MODE=standin
CONFIG=/home/thsxw/cl131/cl1005_multiobj/heldout/cfg/reh_b.json
CONFIG_SHA=14651a82c36cb5ad9909b13f84727226a43fceacdf0dbc26d4df7330cce2bdd2
RUN_DIR=/home/thsxw/cl131/cl1005_multiobj/heldout/reh/b2
# ---- end of literals
COMMON=/home/thsxw/cl131/cl1005_multiobj/heldout/launch/ho_start_common.sh
[ "$(sha256sum "$COMMON" 2>/dev/null | cut -c1-64)" = f0f4c4fc2f8158e328155338205977de428966076bc4fd985bc0afdc5d38bf17 ] || { echo "NOT STARTED: common file absent or digest differs"; exit 3; }
. "$COMMON" || { echo "NOT STARTED: common file did not load"; exit 3; }
wmo_begin "$@"
. /home/thsxw/cl131/cl1005_multiobj/heldout/v2/env.sh || wmo_no "environment script failed"
cd /home/thsxw/cl131/cl1005_multiobj/heldout/v2 || wmo_no "work folder"
[ "$(command -v python)" = /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python ] || wmo_no "another interpreter: $(command -v python)"
wmo_before
wmo_gate
setsid ionice -c2 -n7 nice -n 19 python -B ho_label.py --mode "$MODE" \
  --config "$CONFIG" \
  --config-sha "$CONFIG_SHA" \
  --root "$ROOT" \
  --release "$REL" --release-sha "$REL_SHA" --shared-line "$LINE_SHA" < /dev/null > "$EV/stdout.log" 2>> "$EV/stderr.log" &
wmo_watch $!
