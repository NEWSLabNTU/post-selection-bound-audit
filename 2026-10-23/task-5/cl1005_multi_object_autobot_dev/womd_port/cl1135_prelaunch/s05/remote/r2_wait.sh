D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05
for i in $(seq 1 170); do [ -e $D/CHAIN_DONE ] && break; sleep 10; done
date -Iseconds; ls $D/CHAIN_DONE; cut -c1-260 $D/chain.log | grep -E "^20|rc=|marks|DIFFERENT|block|STOP|T_POST"
