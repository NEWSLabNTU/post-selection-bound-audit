nvidia-smi -L
set -euo pipefail
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
printf '%s  %s\n' 3805e0e1dbc83f940c114a5498eb5dfcfa6f0a913fa14c05edc7ab923522efbf womd_switch_r3_241.py | sha256sum -c -
printf '%s  %s\n' fac8dfd06f73d235fcfbf5342f9791023cdfd2efb1cb1152528616f534ace3b8 womd_owner_mount_241_r3.py | sha256sum -c -
printf '%s  %s\n' 5b5292cc0b0de06a90f28af70cce2c094e6077e0caaf3db18bf6d76dcf9a1104 controller_binding_r3.json | sha256sum -c -
/usr/bin/python3 -I -S -B womd_switch_r3_241.py trial fac8dfd06f73d235fcfbf5342f9791023cdfd2efb1cb1152528616f534ace3b8 5b5292cc0b0de06a90f28af70cce2c094e6077e0caaf3db18bf6d76dcf9a1104
