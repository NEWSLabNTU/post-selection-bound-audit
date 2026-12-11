set -euo pipefail
date -Iseconds
ctl=/home/thsxw/mtr_formal_241/evo_switch_20261202
test -f "$ctl/MTR_INPUT_COPY_RECEIPT.json"
/usr/bin/python3 -I -S -B "$ctl/install_evo_candidates.py" "$ctl/CANDIDATE_INSTALL_PACKET.json"
