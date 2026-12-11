nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
WF=/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2
echo "CLOCK $(date -Iseconds) LOADAVG $(cat /proc/loadavg)"
if [ ! -e "$R/a/rec/measure.json" ]; then echo BUILD_NOT_DONE; exit 3; fi
for f in p1_keys.py p5_count.py mtr_build.py; do echo "CODE $(sha256sum $R/code/$f)"; done
export PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR="$R/cache/mpl" XDG_CACHE_HOME="$R/cache" TMPDIR="$R/tmp"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 16777216
cd "$R/tmp"
LOW="ionice -c2 -n7 nice -n 19"
echo '== receipt'
$PY -I -B -c 'import json,sys; r=json.load(open(sys.argv[1])); src=r.pop("imported_sources", {}); print(json.dumps(r, sort_keys=True)); [print("IMPORTED", k, v["sha256"], v["path"]) for k, v in sorted(src.items())]' "$R/a/out/build_receipt.json"
echo '== measure'
cat "$R/a/rec/measure.json"; echo
wc -l "$R/a/rec/samples.jsonl"
echo '== P1 + U1'
$LOW $PY -B "$R/code/p1_keys.py" "$R/a/out" "$WF" c19fa662cefd2d767f234c490a85bcac413a222a2cf2f0438816a12a48de6e4c; echo "RC p1 $?"
echo '== P5 + U2'
$LOW $PY -B "$R/code/p5_count.py" count "$R/code/plan_a.json" 38fbdbe73ed480ad231f6d5219b2c32ce986d3f46c618815690465110614d35c "$R/a/p5"; echo "RC p5 $?"
echo '== files'
ls -la "$R/a/out" "$R/a/rec" "$R/a/p5"
du -sb "$R"; find "$R" -type f | wc -l
echo "CLOCK_END $(date -Iseconds) LOADAVG_END $(cat /proc/loadavg)"
