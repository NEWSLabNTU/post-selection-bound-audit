nvidia-smi
# read-only: path, digest, time and content of the b1 marker, and the last chain lines
date -Is
D=/tmp3/thsxw_mtr_formal/throughput06_20261206/launch_b1
ls -la --time-style=full-iso $D 2>&1 | head -n 30
sha256sum $D/CHAIN_DONE.json 2>&1
cat $D/CHAIN_DONE.json 2>&1
echo
tail -n 4 /tmp3/thsxw_mtr_formal/mtr0708_chain/state_08/chain.log | cut -c1-700
date -Is
echo B1_MARKER_READBACK_DONE
