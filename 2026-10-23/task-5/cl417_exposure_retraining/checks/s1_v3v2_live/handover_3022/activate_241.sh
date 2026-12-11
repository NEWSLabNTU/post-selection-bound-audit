nvidia-smi --query-gpu=pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null || exit "$?"
set -eu
gpu="$(nvidia-smi --query-gpu=pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null)"
test "$gpu" = '00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
test "$(id -un)" = thsxw
umask 077
exec python3 -I -B -S '/home/thsxw/cl417_exposure/s1_v3v2_live_20261125_3022/controller.py' activate '/home/thsxw/cl417_exposure/s1_v3v2_live_20261125_3022' '6cac2e139420adceb11e2365ec86b88c7acacc106d6137f601131a85ec549d89'
