nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
W=/home/thsxw/cl829_mtr_scoring/site_20261225
cut -c1-1300 $W/keys/keys.log
sha256sum $W/keys/keys.log $W/keys/test_01/full.receipt.json
echo == ; tail -n 3 $W/index_all.log $W/full_s06.log $W/chain/chain.log | cut -c1-300; tail -n 1 $W/copy.log
echo C13_END
