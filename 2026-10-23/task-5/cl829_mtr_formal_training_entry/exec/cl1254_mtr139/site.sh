set -eu
date -Is
A=/var/tmp/thsxw_mtr_womd07_139_20261210
B=/var/tmp/thsxw_mtr_womd08_139_20261212
cd $A
for d in "$A" "$B" "$A/shared"; do echo "$d"; ls -1 "$d" | head -70; done
readlink -f runtime/bin/python
readlink -f "$B/s07"
ls shared/code
ls shared/src
ls shared/entry_evo
ls shared/code/derived
ls runtime/lib
sha256sum production_s07.py "$B/production_s08.py" shared/code/derived/womd_throughput_gpu0.py
nvidia-smi -i 0 --query-gpu=uuid,memory.free --format=csv,noheader
