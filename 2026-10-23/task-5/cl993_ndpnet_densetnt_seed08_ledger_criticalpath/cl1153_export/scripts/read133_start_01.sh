nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1153, read only on 133: space, the lab share mount, the three source ledgers and their folders, the interpreter, load.
echo "NOW $(date -Is) $(hostname)"
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203; V=/var/tmp/thsxw_dense08_root_20261211
df -B1 --output=source,size,used,avail,pcent,target / /mnt/p5plus /home/thsxw/labdrive_home
ls -d "$W"/cl1153_recv_export 2>&1
for d in "$W/ledger_densetnt_20261006" "$W/ledger_densetnt_20261007" "$V/ledger_densetnt_20261008"; do echo "== $d"; ls -la --time-style=full-iso "$d"; sha256sum "$d"/*.json; done
ls -d "$W"/entry* "$W"/n0_* "$W"/native_v1/windows.jsonl; sha256sum "$W"/entry*/*.py "$W"/native_v1/windows.jsonl
nproc; cat /proc/loadavg; which -a python3; python3 -c 'import sys,sqlite3; print(sys.version, sqlite3.sqlite_version)'; python3 -c 'import numpy; print("numpy", numpy.__version__)'
ls -d "$W"/*venv* "$W"/env* 2>/dev/null
sleep 20; echo "NOW $(date -Is)"; df -B1 --output=avail,target / /mnt/p5plus
