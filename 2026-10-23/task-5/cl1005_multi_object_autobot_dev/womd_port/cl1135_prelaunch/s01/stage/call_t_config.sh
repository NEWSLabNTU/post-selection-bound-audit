#!/bin/bash
# One start of the WOMD multi-object label process on server 241.  usage: RELEASE_PATH RELEASE_SHA256 START_LINE_SHA256
# call_formal.sh and call_rehearsal.sh differ in the four lines between the marks and nowhere else.
# ---- literals
MODE=standin
CONFIG=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s01/config_reh.json
CONFIG_SHA=071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
RUN_DIR=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s01/t_config/formal
# ---- end of literals
COMMON=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s01/wmo_start_common.sh
[ "$(sha256sum "$COMMON" 2>/dev/null | cut -c1-64)" = 8cb43049d8a002c7bd734aafa35ab7cca8ad8bf71ec7433f96d5490f86cfe2f1 ] || { echo "NOT STARTED: common file absent or digest differs"; exit 3; }
. "$COMMON" || { echo "NOT STARTED: common file did not load"; exit 3; }
wmo_begin "$@"
. /home/thsxw/cl131/cl1005_multiobj/womd/v4/env.sh || wmo_no "environment script failed"
cd /home/thsxw/cl131/cl1005_multiobj/womd/v4 || wmo_no "work folder"
[ "$(command -v python)" = /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python ] || wmo_no "another interpreter: $(command -v python)"
wmo_before
wmo_gate
ionice -c2 -n7 nice -n 19 python -B wmo_label.py --mode "$MODE" \
  --config "$CONFIG" \
  --config-sha "$CONFIG_SHA" \
  --root "$ROOT" \
  --release "$REL" --release-sha "$REL_SHA" --shared-line "$LINE_SHA" > "$EV/stdout.log" 2> >(tee "$EV/stderr.log" >&2) &
wmo_watch $!
