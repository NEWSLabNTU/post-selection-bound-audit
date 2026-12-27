set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
A=$J/parallel06_01
test "$(hostname)" = newslab-server243
test "$(id -un)" = thsxw
cd "$J"
echo '505b1690c35852053f81382453a479aac523da92f510cc2a536fbc255c1e16a1  SUMS
3c5157a247dd4f20e4d2530e75756339b5c1e196c616e01cf9a39394b35833d3  switch_n2_06/SUMS' | sha256sum -c -
sha256sum -c --quiet SUMS
(cd switch_n2_06;sha256sum -c --quiet SUMS)
date -Is
cd "$A"
echo '4e1e7d238b96765765ec0dca13055a2462582df2b319325594626d12faac97a4  parallel_runner.py' | sha256sum -c -
echo 'ddec0659860237bc4dbd524757d50971f58f615d4be2f503989db99c92d58a18  guard.py' | sha256sum -c -
echo '6b047008b4bc0b2c66c17b9b640f4f3700a63cf1ea16c62f0b041981903b5cc1  takeover.sh' | sha256sum -c -
python3 -IB guard.py
test ! -e takeover.log
tmux new-session -d -s cl06_parallel_n2 -c "$A" 'set -C; bash takeover.sh > takeover.log 2>&1'
tmux list-panes -t cl06_parallel_n2 -F '#S #{pane_pid}'
