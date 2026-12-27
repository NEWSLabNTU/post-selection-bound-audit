#!/bin/bash
# One start of the WOMD multi-object label process on server 241.  usage: RELEASE_PATH RELEASE_SHA256 START_LINE_SHA256
# call_formal.sh and call_rehearsal.sh differ in the four lines between the marks and nowhere else.
# ---- literals
MODE=standin
CONFIG=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s02/config_reh.json
CONFIG_SHA=3abcec45b9bbe664d5bba55a1c76fe43dd997314b1b38357f7842dd416e68ba9
RUN_DIR=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05/t_block_r2/formal
# ---- end of literals
COMMON=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s02/wmo_start_common.sh
[ "$(sha256sum "$COMMON" 2>/dev/null | cut -c1-64)" = 23599501d9be50b449db78ad2c14e9b3ed363604736703950cc4f6cdbeee9d81 ] || { echo "NOT STARTED: common file absent or digest differs"; exit 3; }
. "$COMMON" || { echo "NOT STARTED: common file did not load"; exit 3; }
T_READ=0; T_HOLD=40; . /home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05/t_host.sh; wmo_begin "$@"
. /home/thsxw/cl131/cl1005_multiobj/womd/v4/env.sh || wmo_no "environment script failed"
cd /home/thsxw/cl131/cl1005_multiobj/womd/v4 || wmo_no "work folder"
[ "$(command -v python)" = /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python ] || wmo_no "another interpreter: $(command -v python)"
wmo_before
wmo_gate
ionice -c2 -n7 nice -n 19 /usr/bin/python3 -B /home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05/noisy.py --mode "$MODE" \
  --config "$CONFIG" \
  --config-sha "$CONFIG_SHA" \
  --root "$ROOT" \
  --release "$REL" --release-sha "$REL_SHA" --shared-line "$LINE_SHA" > "$EV/stdout.log" 2> >(tee "$EV/stderr.log" >&2) &
wmo_watch $!
