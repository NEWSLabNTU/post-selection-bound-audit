W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/cl1135/s01
df -B1 --output=target,avail /home /mnt/evo
[ -e $D ] && { echo "STOP: exists"; exit 3; }
mkdir -m 700 $D $D/q && cd $D/q && echo '__B64__' | base64 -d > q.tar
[ "$(sha256sum q.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf q.tar && sha256sum *
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C=$W/cfg_v4/config_real.json; CS=071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
R=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json; RS=6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588
export CUDA_VISIBLE_DEVICES= 
date -Iseconds
nice -n 19 $PY -I -B q3_source_check.py $C $CS f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3 > q3.log 2>&1; echo "q3 exit $?" | tee q3.rc
nice -n 19 $PY -I -B q2_identity.py $C $CS $R $RS RUNTIME_READBACK_241.json Q2.json > q2.log 2>&1; echo "q2 exit $?" | tee q2.rc
date -Iseconds
echo "== q3"; cat q3.log; echo "== q2"; cat q2.log; sha256sum q2.log q3.log Q2.json
