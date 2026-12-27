set -eu
date -Is
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
cd /home/thsxw/mtr_formal_241/throughput06_20261206/code
test "$PWD" = "$(pwd -P)"
cd cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work
sha256sum entry.py editor.py mtr_adapter.py
cd /home/thsxw
command -v tmux
command -v ionice
/usr/bin/python3 -IBS -c 'import sys; print(sys.version_info)'
for name in MT_CL1330_ORDER_HIGH_06 MT_CL1330_ORDER_HIGH_06_code MT_CL1330_06/HOLD MT_CL1330_06/COMMON_STOP cl1284_mtr06_gpu0/COMMON_STOP cl1286_mtr06_gpu0/COMMON_STOP mtr_formal_241/mt_cl1308_a02/COMMON_STOP; do
 test ! -e "$name" && test ! -L "$name" || exit 47
done
sha256sum cl1286_mtr06_gpu0.CL1330/START
tail -n 1 MT_CL1330_06/receipt
cat MT_CL1330_06/EXIT
date -Is
