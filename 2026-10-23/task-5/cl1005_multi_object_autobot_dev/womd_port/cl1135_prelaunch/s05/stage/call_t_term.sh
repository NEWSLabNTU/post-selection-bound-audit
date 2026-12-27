#!/bin/bash
# One start of the WOMD multi-object label process on server 241.  usage: RELEASE_PATH RELEASE_SHA256 START_LINE_SHA256
# call_formal.sh and call_rehearsal.sh differ in the four lines between the marks and nowhere else.
# ---- literals
MODE=standin
CONFIG=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05/config_term.json
CONFIG_SHA=9c9a59ed4a9ecc0127df5f45a445d331164f1eb9447e16984947e68c77c2a29e
RUN_DIR=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05/t_term/formal
# ---- end of literals
COMMON=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05/wmo_start_common.sh
[ "$(sha256sum "$COMMON" 2>/dev/null | cut -c1-64)" = 05e4f9b71bce40d26ea7a8108e618440001bab46eaaeccf50c32b25179a8c81d ] || { echo "NOT STARTED: common file absent or digest differs"; exit 3; }
. "$COMMON" || { echo "NOT STARTED: common file did not load"; exit 3; }
T_READ=15; T_HOLD=60; . /home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05/t_host.sh; wmo_begin "$@"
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
