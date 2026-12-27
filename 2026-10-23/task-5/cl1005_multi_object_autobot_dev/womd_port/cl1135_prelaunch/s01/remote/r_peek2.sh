D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s01
for i in $(seq 1 48); do [ -e $D/CHAIN_DONE ] && break; grep -q "preflight_b_r3 positive rc" $D/chain.log && break; sleep 10; done
cut -c1-700 $D/chain.log | tail -n +10 | tail -40; [ -f $D/pre_positive.log ] && cut -c1-1500 $D/pre_positive.log | tail -8; date
