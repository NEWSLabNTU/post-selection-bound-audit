set -eu
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
df -B1 --output=avail /home | tail -1
E=/home/thsxw/cl812_s08_rehearsal_01/cl1001_exec
cd $E
for f in EXPECT_s08_r1.json:2fd011fc26a43a2efb1b2d556829f5a2a7e333783d1beb4b2edffc849f1b7d35 P4_CONFIG_s08_r2.json:b62173e34d7ea6e94e50e4e66989c3948263fd574caf2b5efdc3f341d665ecf9 DISP_EXPECT_s08_r3.json:900b896fcf0d95276ceeb46410b41c963d24cc224b7d280fdfe5c62e083c4571 score_run_s08_s1.sh:1d7ea50473fb0f56e5a97cde9ff61fb09e9fba6cc0e02b025c265c076920c7bc; do echo "${f#*:}  ${f%%:*}" | sha256sum -c -; done
sha256sum p4_score_r2.py check_disposition_241.py check_seed_241.py
grep -q CHAIN_DONE CHAIN_*.log
test ! -e SCORE_s08_s1.log
test ! -e /home/thsxw/cl812_s08_rehearsal_01/pair_01/run/score.primary
pgrep -u thsxw -f "p4_fixture.py|p4_score_r2.py|check_seed_241.py" && { echo STOP: another CL1001 process runs; exit 6; } || true
nohup setsid bash score_run_s08_s1.sh > /dev/null 2>&1 < /dev/null &
sleep 2
cat SCORE_s08_s1.log
echo LAUNCHED
