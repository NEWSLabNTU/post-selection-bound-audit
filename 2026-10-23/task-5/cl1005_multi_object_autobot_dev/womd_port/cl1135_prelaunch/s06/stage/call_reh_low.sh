#!/bin/bash
# One start of the WOMD multi-object label process on server 241.  usage: RELEASE_PATH RELEASE_SHA256 START_LINE_SHA256
# call_formal.sh and call_rehearsal.sh differ in the four lines between the marks and nowhere else.
# ---- literals
MODE=standin
CONFIG=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06/config_reh.json
CONFIG_SHA=06968da41e8db87f468fbb7cdf816e7ede033b969c2967052a4248f68e616a22
RUN_DIR=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06/reh/formal
# ---- end of literals
COMMON=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06/wmo_start_common.sh
[ "$(sha256sum "$COMMON" 2>/dev/null | cut -c1-64)" = 0195ca616b9da3e34558607853cc4388517454e2b1afb575b8d77d9896ab6e9d ] || { echo "NOT STARTED: common file absent or digest differs"; exit 3; }
. "$COMMON" || { echo "NOT STARTED: common file did not load"; exit 3; }
smi() { echo 100; }; wmo_begin "$@"
. /home/thsxw/cl131/cl1005_multiobj/womd/v4/env.sh || wmo_no "environment script failed"
cd /home/thsxw/cl131/cl1005_multiobj/womd/v4 || wmo_no "work folder"
[ "$(command -v python)" = /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python ] || wmo_no "another interpreter: $(command -v python)"
wmo_before
wmo_gate
setsid ionice -c2 -n7 nice -n 19 python -B wmo_label.py --mode "$MODE" \
  --config "$CONFIG" \
  --config-sha "$CONFIG_SHA" \
  --root "$ROOT" \
  --release "$REL" --release-sha "$REL_SHA" --shared-line "$LINE_SHA" < /dev/null > "$EV/stdout.log" 2>> "$EV/stderr.log" &
wmo_watch $!
