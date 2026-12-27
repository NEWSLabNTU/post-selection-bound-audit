nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
W=/home/thsxw/cl829_mtr_scoring/site_20261225
one() { [ -e "$2" ] || { echo "MISSING $1"; return 0; }; echo "=====BEGIN $1 $(grep -v '^PROGRESS' "$2" | sha256sum | cut -c1-64)"; grep -v '^PROGRESS' "$2"; echo "=====END $1"; }
one copy.log $W/copy.log
one index_all.log $W/index_all.log
one small_s06_b.log $W/small_s06_b.log
one full_s06.log $W/full_s06.log
one full_s07.log $W/full_s07.log
one keys.log $W/keys/keys.log
one chain.log $W/chain/chain.log
one disp_s06.log $W/disp_r2/disp_s06.log
one disp_s07.log $W/disp_r2/disp_s07.log
one n6.log $W/n6/n6.log
one sup.log $W/sup01/sup.log
one kept.log $W/sup01/kept.log
one sup2.log $W/sup02/sup02.log
echo F02_END
