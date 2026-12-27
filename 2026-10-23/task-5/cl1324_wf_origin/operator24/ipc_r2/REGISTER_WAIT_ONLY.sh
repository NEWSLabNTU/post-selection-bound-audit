set -euo pipefail
umask 077
ulimit -c 0
export PATH=/usr/bin:/bin
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
test "$(stat -c '%u:%a' .)" = 1000090:700
test "$(cat /proc/sys/kernel/random/boot_id)" = a11acd87-d3ec-4314-b818-3d5377592b66
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
B=/home/thsxw/WF_O_LINK24
O=/home/thsxw/WF-O-CL1307-a01
for p in "$O" "$O.entry" "$O.grant.json" "$O.server23" "$O.issue23" "$O.occupied24" WF_O_CL1306 WF_CL1324/state/O.registration.json WF_CL1324/state/O.event WF_CL1324/state/O.HOLD WF_CL1324/state/O.handover.json /tmp/tmux-1000090/WFO1307a01; do
  test ! -e "$p" && test ! -L "$p" || exit 32
done
printf '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8  %s\n' "$P" | sha256sum -c -
printf '2956760debc5e922077720e9fe27b5f38a349116714d41b2c5051601cc25b7e0  WF_CL1324/state/prepared.json\nada8ae62927a476b2893e9330c3920c449c2e9fe515e4c707ada18cf4e240976  WF_CL1324/MANIFEST.json\n' | sha256sum -c -
cd "$B"
test "$(pwd -P)" = "$B"
for sub in . code state; do test "$(stat -c '%u:%a' "$sub")" = 1000090:700; done
test -z "$(ls -A state)"
sha256sum -c - <<'PINS'
37798e8e921fd2b4097a0515e21edae66d588bb482655c4c25528449c0b352e2  LAYOUT.json
dac68ac01b1ac5b4f73e91925fbba4e022820965111d0c7e1f3c685b793d2bfa  code/coord_once.py
a5b34407abb5645df633c70458101667fb0ba4777b92e644620a2bda966ce54b  code/event241.py
e373cca9b8efea512b498e8c645e55e435cfe9cd6ce82ea59d4c15a5ee34b47a  code/operator_entry24.py
59334c6b5c0250ea5ca3ac3dd38b310a47b8caa2e0edb7523ce1eb73f3bf51bc  code/send24.py
c9039e171dfec9b08c79f4075014919f2b054746d43b3d5bbe5c6d534463d01a  code/wf_main.py
022f539a4b025db049f9799b3591869c4ae0114a54250e447126664be54ec7d1  code/wf_parent24.py
PINS
exec /usr/bin/env -i PATH=/usr/bin:/bin HOME=/home/thsxw SHELL=/bin/bash LC_ALL=C.UTF-8 CUDA_VISIBLE_DEVICES='' /usr/bin/tmux -L WFO1307a01 -f /dev/null new-session -d -x 180 -y 40 -s WF-O-CL1307-a01 "$P" -I -B "$B/code/wf_main.py" 37798e8e921fd2b4097a0515e21edae66d588bb482655c4c25528449c0b352e2
