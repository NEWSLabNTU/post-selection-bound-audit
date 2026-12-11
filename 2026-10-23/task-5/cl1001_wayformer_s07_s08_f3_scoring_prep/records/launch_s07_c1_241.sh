set -eu
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
df -B1 --output=avail /home | tail -1
E=/home/thsxw/cl812_s07_rehearsal_01/cl1001_exec
cd $E
for f in EXPECT_s07_r1.json:a86de572a02fd1bebd21a3ddc16a3ccabcc91839207e70c1af73d0102a461e66 P4_CONFIG_s07_r1.json:7b373568f4b9c9d151d2a9691cc32b4ac2e0e73ae37f161bbdc85d947ecc5772 chain_s07_c1.sh:9245586184d73895f3f76846328c2bf183c6a2c9fcd3ca94e9a2a896b235c186; do echo "${f#*:}  ${f%%:*}" | sha256sum -c -; done
test ! -e CHAIN_s07_c1.log
pgrep -u thsxw -f "p4_fixture.py|check_seed_241.py" && { echo STOP: another CL1001 process runs; exit 6; } || true
nohup setsid bash chain_s07_c1.sh > /dev/null 2>&1 < /dev/null &
sleep 2
cat CHAIN_s07_c1.log
echo LAUNCHED
