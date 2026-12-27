D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06
for i in $(seq 1 110); do [ -e $D/CHAIN_B_DONE ] && break; sleep 10; done; date -Iseconds; ls $D/CHAIN_B_DONE
