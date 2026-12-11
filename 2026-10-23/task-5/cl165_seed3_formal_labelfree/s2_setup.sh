set -u
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
S2=/home/thsxw/cl131/formal_s20261007; C=/home/thsxw/cl131/formal_s20261008
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "== cache_v2"
sha256sum $S2/cache_v2/HEADER.json $S2/cache_v2/WINDOWS.jsonl
[ "$(sha256sum $S2/cache_v2/HEADER.json | cut -c1-64)" = b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002 ] || { echo "STOP: cache header"; exit 4; }
[ "$(sha256sum $S2/cache_v2/WINDOWS.jsonl | cut -c1-64)" = 0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57 ] || { echo "STOP: cache windows"; exit 4; }
echo "== seed2 code dir"; du -sb $S2/code; find $S2/code -type f -not -path '*__pycache__*' | wc -l
test -e $C/code && { echo "STOP: $C/code exists"; exit 3; }
mkdir -p $C/code $C/t3 $C/out
(cd $S2/code && find . -type f -not -path '*__pycache__*' -print0 | sort -z | xargs -0 sha256sum) > $C/out/s2_code_src_sha.txt
(cd $S2/code && find . -type f -not -path '*__pycache__*' -print0 | tar --null -T - -cf -) | (cd $C/code && tar -xpf -)
(cd $C/code && find . -type f -print0 | sort -z | xargs -0 sha256sum) > $C/out/s2_code_dst_sha.txt
cmp $C/out/s2_code_src_sha.txt $C/out/s2_code_dst_sha.txt && echo CODE_COPY_IDENTICAL || { echo "STOP: code copy differs"; exit 4; }
wc -l < $C/out/s2_code_dst_sha.txt; sha256sum $C/out/s2_code_dst_sha.txt
cd $C/code
sha256sum THROUGHPUT_7bT_WINDOWS.csv THROUGHPUT_7bT_WINDOWS.txt MAP_TIE_ORDER_403_RECORDS.csv cl135_steps.py bound_seed2.json cl131/*.py 2>&1
grep -E "THROUGHPUT_7bT_WINDOWS.csv|MAP_TIE|cl135_steps.py" $C/out/s2_code_dst_sha.txt
env PYTHONPATH=$C/code $PY -B -c "from cl131.common import tools_sha256;print('tools_sha256',tools_sha256())" < /dev/null
echo "== cl143 t3 script"
sha256sum /home/thsxw/cl131/cl143_t3/cl143_t3.py
cp -p /home/thsxw/cl131/cl143_t3/cl143_t3.py $C/t3/
sha256sum $C/t3/cl143_t3.py
ls /home/thsxw/cl131/formal_s20261007/inplace_equiv/THROUGHPUT_7bT_WINDOWS.csv && sha256sum /home/thsxw/cl131/formal_s20261007/inplace_equiv/THROUGHPUT_7bT_WINDOWS.csv
echo "== seed2 ledger header"; sha256sum $S2/ledger/HEADER.json $S2/ledger/LEDGER.jsonl; wc -l < $S2/ledger/LEDGER.jsonl
df -B1 /home
echo === end
