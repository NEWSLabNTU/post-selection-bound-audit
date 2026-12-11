nvidia-smi
set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
WF=/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2
echo "CLOCK $(date -Iseconds) LOADAVG $(cat /proc/loadavg)"
AVAIL=$(df -B1 --output=avail /mnt/disk1 | tail -1 | tr -d ' ')
echo "DF_AVAIL $AVAIL floor 4000000000000"
if [ "$AVAIL" -lt 4000000000000 ]; then echo DF_GATE_FAIL; exit 3; fi
if [ -e "$R" ]; then echo TASK_DIR_EXISTS; exit 3; fi
mkdir "$R" && mkdir "$R/code" "$R/inputs" "$R/cache" "$R/tmp" "$R/smoke" "$R/smoke/out" "$R/smoke/work" "$R/selftest"
echo '__B64__' | base64 -d > "$R/payload.tar"
GOT=$(sha256sum < "$R/payload.tar" | cut -d' ' -f1)
echo "PAYLOAD_SHA observed $GOT expected __TARSHA__"
if [ "$GOT" != "__TARSHA__" ]; then echo PAYLOAD_MISMATCH; exit 4; fi
tar -xf "$R/payload.tar" -C "$R/code"
cp "$R/code/mtr_read_config.json" "$R/inputs/mtr_read_config.json"
(cd "$R/code" && sha256sum *)
sha256sum "$R/inputs/mtr_read_config.json"
export PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR="$R/cache/mpl" XDG_CACHE_HOME="$R/cache" TMPDIR="$R/tmp"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 16777216
echo "ULIMIT_V $(ulimit -v)"
cd "$R/tmp"
LOW="ionice -c2 -n7 nice -n 19"
echo '== P5 selftest'
$LOW $PY -B "$R/code/p5_count.py" selftest "$R/code/plan_smoke.json" __PLAN_SMOKE_SHA__; echo "RC p5_selftest $?"
echo '== smoke build (first 5 scenes)'
$LOW $PY -B "$R/code/run_measured.py" "$R/smoke/rec" "$R/smoke/out" 1800 -- $PY -B "$R/code/mtr_build.py" "$R/code/plan_smoke.json" __PLAN_SMOKE_SHA__; echo "RC smoke_runner $?"
cat "$R/smoke/rec/child_stdout.txt"; echo
cat "$R/smoke/rec/samples.jsonl"
ls -la "$R/smoke/out" "$R/smoke/work" "$R/smoke/work/tmp"
echo '== native.log tail'
tail -n 15 "$R/smoke/out/native.log"
echo '== imported sources'
$PY -I -B -c 'import json,sys; r=json.load(open(sys.argv[1])); [print("IMPORTED", k, v["sha256"], v["path"]) for k, v in sorted(r.get("imported_sources", {}).items())]' "$R/smoke/out/build_receipt.json"
echo '== P1 rehearsal (subset)'
$LOW $PY -B "$R/code/p1_keys.py" "$R/smoke/out" "$WF" __WF_FILE_LIST_SHA__ --subset; echo "RC p1_subset $?"
echo '== P5 count rehearsal'
$LOW $PY -B "$R/code/p5_count.py" count "$R/code/plan_smoke.json" __PLAN_SMOKE_SHA__ "$R/smoke/p5"; echo "RC p5_smoke $?"
echo '== P4 selftest'
$LOW $PY -B "$R/code/p4_tools.py" selftest "$R/smoke/out/0.h5" "$R/selftest/p4"; echo "RC p4_selftest $?"
echo '== P6 selftest'
FIRST=$($PY -I -B -c 'import json,sys; print(json.load(open(sys.argv[1]))["scenes"][0]["path"])' /mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL75_h5_serial_v4/inputs/batch1_scene_manifest.json)
$LOW $PY -B "$R/code/p6_scenes.py" selftest "$FIRST" "$R/selftest/p6"; echo "RC p6_selftest $?"
echo "== task dir"
du -sb "$R"; find "$R" -type f | wc -l
echo "CLOCK_END $(date -Iseconds) LOADAVG_END $(cat /proc/loadavg)"
