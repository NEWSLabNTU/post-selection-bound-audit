nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins; uptime; free -g | head -2; df -BG /home/thsxw | tail -1
N=/home/thsxw/cl131/cl298_womd_port; V=$N/v3
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
for d in c_run_v3 c_run_v3.started c_run_v3.rc c_run_v3.sh c_run_v3.log; do test -e $N/$d && { echo "STOP: $N/$d exists"; exit 3; }; done
test -f $N/v3stub/stage.done || { echo "STOP: rehearsal not done"; exit 3; }
pgrep -u thsxw -f "cl298_|stub_real_b|stub_guards_b|stub_c_v3" && { echo "STOP: a cl298 process is running"; exit 3; }
cd $V
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk deploy_v3.tar 388f8cce1ef750e24e38b3133acae1953a7cfc63aec909a66498d64e6e60d1df
chk cl298_core.py a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
chk cl298_c.py 634a4b117ead7dae13670ef64b3b135c1a8560922e9363937f63285d99156f9b
chk config_c.json c3a4d6291a2842bd0468e0d14088164e51bcd2ad40116bd3a1de1f5e10541bae
chk stand_in.py 98a2b487b196ed68afbcd8db83f0528867b8ee505f4232a2c5e5e48aaa03f814
chk adapters.py 3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481
echo "== v3 closed-set test record"; sha256sum tests.out tests.rc; cat tests.rc; grep ' \.\.\. ' tests.out
{ declare -p N V PY C2 V12 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$C2/code:$V12
date -Ins > $N/c_run_v3.started
/usr/bin/time -v -o $N/c_run_v3.time nice -n 19 ionice -c3 $PY -B $V/cl298_c.py run --config $V/config_c.json --out $N/c_run_v3 < /dev/null > $N/c_run_v3.stdout 2> $N/c_run_v3.stderr; echo $? > $N/c_run_v3.rc
date -Ins > $N/c_run_v3.done
RUN
} > $N/c_run_v3.sh
cat $N/c_run_v3.sh
nohup setsid bash $N/c_run_v3.sh > $N/c_run_v3.log 2>&1 < /dev/null &
sleep 5; echo launched; cat $N/c_run_v3.started; ls $N
