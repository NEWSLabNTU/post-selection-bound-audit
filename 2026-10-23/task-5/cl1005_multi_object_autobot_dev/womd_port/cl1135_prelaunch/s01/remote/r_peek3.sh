D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s01
for i in $(seq 1 54); do [ -e $D/CHAIN_DONE ] && break; grep -q "^second start rc" $D/chain.log && break; sleep 10; done
cut -c1-420 $D/chain.log | sed -n '/preflight_b_r3 positive/,$p'; date
