D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05
date -Iseconds; sed -n '/== P-5 a terminal/,$p' $D/chain.log | cut -c1-330
