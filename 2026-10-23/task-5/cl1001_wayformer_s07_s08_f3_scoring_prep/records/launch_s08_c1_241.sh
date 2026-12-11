set -eu
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
df -B1 --output=avail /home | tail -1
E=/home/thsxw/cl812_s08_rehearsal_01/cl1001_exec
cd $E
for f in EXPECT_s08_r1.json:2fd011fc26a43a2efb1b2d556829f5a2a7e333783d1beb4b2edffc849f1b7d35 P4_CONFIG_s08_r2.json:b62173e34d7ea6e94e50e4e66989c3948263fd574caf2b5efdc3f341d665ecf9 chain_s08_c1.sh:d2d9cb2979463daad4a5c1529fa50fdf02faa0b6a21f7d8da24e955c10a11a1c; do echo "${f#*:}  ${f%%:*}" | sha256sum -c -; done
test ! -e CHAIN_s08_c1.log
pgrep -u thsxw -f "p4_fixture.py|check_seed_241.py" && { echo STOP: another CL1001 process runs; exit 6; } || true
nohup setsid bash chain_s08_c1.sh > /dev/null 2>&1 < /dev/null &
sleep 2
cat CHAIN_s08_c1.log
echo LAUNCHED
