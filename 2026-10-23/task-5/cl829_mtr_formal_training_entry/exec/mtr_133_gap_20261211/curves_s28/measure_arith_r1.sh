# Read-only: space on this host, and (139) the arithmetic measurement on CPU, one thread, nice 19.
echo "NOW $(date -Iseconds) $(hostname)"; df -B1 --output=avail,size,target / /var/tmp /mnt/wd /mnt/p5plus /home/thsxw/labdrive_home 2>/dev/null
for d in /var/tmp/thsxw_mtr_womd07_* /var/tmp/thsxw_mtr_womd06_* /var/tmp/thsxw_mtr_womd08_* /mnt/wd/thsxw/thsxw_mtr_*; do [ -d "$d" ] && echo "$(du -sb "$d" 2>/dev/null | cut -f1) $d"; done
D=/mnt/wd/thsxw/thsxw_mtr_womd06_139_noise_20261212; [ -d "$D" ] || exit 0; cd "$D"
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools" CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONHASHSEED=20261006 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 CUDA_VISIBLE_DEVICES=
nice -n 19 runtime/bin/python -B - "$D" <<'PY' 2>&1 | grep -v Warning | tail -n 12
@@PY@@
PY
