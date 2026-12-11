# CL436 supplement 12, CL604: run launch33_part3.sh once. It starts master33_part3.sh only if every one of its checks
# passes; otherwise it prints NOT STARTED and exits 3. No retry. R_OVERRIDE and PY_OVERRIDE exist only for the local
# stand-in rehearsal. Time values (CL604 section 4): none here; the launcher's 'sleep 12' is explained in the launcher.
R=${R_OVERRIDE:-/home/thsxw/cl436_womd_reader}
PY=${PY_OVERRIDE:-/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python}
bash "$R/tests_s12b/launch33_part3.sh" "$R" "$PY"
echo "launcher rc $?"
