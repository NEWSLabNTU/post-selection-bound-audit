set -eu
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
df -B1 --output=avail /home | tail -1
E=/home/thsxw/cl812_s07_rehearsal_01/cl1001_exec
cd $E
for f in EXPECT_s07_r1.json:a86de572a02fd1bebd21a3ddc16a3ccabcc91839207e70c1af73d0102a461e66 P4_CONFIG_s07_r1.json:7b373568f4b9c9d151d2a9691cc32b4ac2e0e73ae37f161bbdc85d947ecc5772 DISP_EXPECT_s07_r3.json:9f1db84df1384d54ae69c32f4e3a2e439ce827701f397207a8d8fcd9b6a71bdb score_run_s07_s1.sh:90cab95f9c0393e53cc69198a498201e9ccd4e189fe38e8e254b6d5ca41f20bf; do echo "${f#*:}  ${f%%:*}" | sha256sum -c -; done
sha256sum p4_score_r2.py check_disposition_241.py check_seed_241.py
grep -q CHAIN_DONE CHAIN_*.log
test ! -e SCORE_s07_s1.log
test ! -e /home/thsxw/cl812_s07_rehearsal_01/pair_01/run/score.primary
pgrep -u thsxw -f "p4_fixture.py|p4_score_r2.py|check_seed_241.py" && { echo STOP: another CL1001 process runs; exit 6; } || true
nohup setsid bash score_run_s07_s1.sh > /dev/null 2>&1 < /dev/null &
sleep 2
cat SCORE_s07_s1.log
echo LAUNCHED
