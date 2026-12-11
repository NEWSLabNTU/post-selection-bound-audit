# CL447 supplement 12 item 5: the relayed copy on 241 re-checked before the 142 directory is removed; read-only
nvidia-smi -L
T=/mnt/evo/thsxw/cl447_s13
date -Iseconds
cd $T/mnt_disk1 && nice -n 19 sha256sum -c --quiet $T/inputs/inputs_0001.sha256 && echo "INPUTS_OK n=$(wc -l < $T/inputs/inputs_0001.sha256)" || echo INPUTS_FAIL
date -Iseconds
