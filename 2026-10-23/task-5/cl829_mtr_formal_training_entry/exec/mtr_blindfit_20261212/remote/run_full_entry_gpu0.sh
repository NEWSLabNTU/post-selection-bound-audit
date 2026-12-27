nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
set -eu
root=/home/thsxw/cl829_mtr_policy/blindfit_r3
date -Is
grep -q '^UNIT_RC 0' "$root/unit.log" && echo UNIT_OK
FREE=$(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)
echo "GPU0_FREE_MIB $FREE"
nvidia-smi -i 0 --query-compute-apps=pid,used_memory,process_name --format=csv,noheader
test "$FREE" -ge 6000
test ! -e "$root/obs"
mkdir -p "$root/obs"
cat > "$root/run_obs.sh" <<'RUNEND'
root=/home/thsxw/cl829_mtr_policy/blindfit_r3
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 CUDA_DEVICE_ORDER=PCI_BUS_ID
cd "$root/code"
date -Is
"$py" -B tests/obs_driver.py "$root/code" "$root/obs/a" F01_finite F02_infinity F03_abstention F04_undefined_1se F06_controlled_failure F09_nonfinite F11_refused_real_binding F12_refused_after_success F15_truth_nan F16_late_completion F20_wrapper_refused; echo OBS_A_RC $?
"$py" -B tests/obs_driver.py "$root/code" "$root/obs/b" F01_finite; echo OBS_B_RC $?
for d in a b; do echo "HANDOFF $d $(grep -o 'handoff_sha256[^,]*' $root/obs/$d/runs/F01_finite/public/F01-finite/RECEIPT.json)"; done
date -Is
echo BLINDFIT_OBS_END
RUNEND
setsid nohup nice -n 15 ionice -c 2 -n 7 bash "$root/run_obs.sh" > "$root/obs.log" 2>&1 < /dev/null &
echo PID $!
