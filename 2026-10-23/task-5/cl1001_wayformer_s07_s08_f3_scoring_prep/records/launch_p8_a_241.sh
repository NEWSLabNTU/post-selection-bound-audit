set -eu
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
df -B1 --output=avail /home | tail -1
ROOT=/home/thsxw/cl1001_placebo_rehearsal_01
cd $ROOT/exec
sha256sum cl240_core.py wf_placebo.py test_wf_placebo_port.py placebo_rehearsal.py run_p8_a_241.sh P8_CONFIG_s06_r1.json P8_REFUSE_CONFIG_r1.json
test ! -e $ROOT/RUN_P8_A.log
pgrep -u thsxw -f "placebo_rehearsal.py|test_wf_placebo_port.py|p4_fixture.py|p4_score_r2.py" && { echo STOP: another process; exit 6; } || true
nohup setsid bash run_p8_a_241.sh > /dev/null 2>&1 < /dev/null &
sleep 2
cat $ROOT/RUN_P8_A.log
echo LAUNCHED
