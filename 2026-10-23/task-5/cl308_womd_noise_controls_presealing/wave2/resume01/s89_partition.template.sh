nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL477 wave 2: one finished positive partition, beside the stored wave-1 seed 07 partition of the same method and
# amplitude.  Read-only.  Leaves 241: metadata files without scenes (HEADER, LAUNCHES, RUNS), digests, counts.
# No INDEX row, shard name, scene id or other process's command line is printed (CL539 ruling 5).
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; S=$W/status
export LC_ALL=C
STAGE=pos_@SEED@_@METHOD@_@A@
echo "NOW $(date -Ins)"
part() {
  D=$W/data/$2/@METHOD@/a@A@
  if [ ! -d "$D/w" ]; then echo "P $1 PARTITION absent"; return; fi
  for f in HEADER.json INDEX.jsonl LAUNCHES.jsonl RUNS.jsonl; do
    echo "P $1 META_$f $(sha256sum < "$D/$f" | cut -c1-64) $(stat -c %s "$D/$f")"
  done
  for f in HEADER.json LAUNCHES.jsonl RUNS.jsonl; do echo "P $1 B64_$f $(base64 -w0 "$D/$f")"; done
  I=$D/INDEX.jsonl
  echo "P $1 LINES $(wc -l < "$I")"
  echo "P $1 LAST_BYTE $(tail -c 1 "$I" | od -An -c | tr -d ' ')"
  echo "P $1 WINDOWS $(grep -oE '"scenario_id":"[^"]+"' "$I" | sort -u | wc -l)"
  echo "P $1 PROJECTION $(sed -E 's/,"sha256":("[0-9a-f]+"|null)//' "$I" | sha256sum | cut -c1-64)"
  echo "P $1 SHARD_DIGESTS $(grep -oE ',"sha256":"[0-9a-f]{64}"' "$I" | sort -u | wc -l)"
  echo "P $1 ROWS $(grep -oE '"n_rows":[0-9]+' "$I" | awk -F: '{s+=$2} END {printf "%.0f", s}')"
  echo "P $1 ZERO $(grep -cE '"n_rows":0,' "$I")"
  echo "P $1 INDEX_NAMES $(grep -oE '"file":"w/[^"]+"' "$I" | sed -E 's/"file":"w\/(.*)"/\1/' | sort | sha256sum | cut -c1-64)"
  echo "P $1 DISK_NAMES $(ls -A "$D/w" | sort | sha256sum | cut -c1-64)"
  echo "P $1 DISK_FILES $(ls -A "$D/w" | wc -l)"
  echo "P $1 DISK_BYTES $(find "$D/w" -type f -printf '%s\n' | awk '{s+=$1} END {printf "%.0f", s}')"
}
part target @SEED@
part ref 20261007
for s in 20261006 20261007; do
  M=$W/gates_wave1/SEED_MANIFEST_$s.jsonl
  echo "MAN_SHA $s $(sha256sum < "$M" | cut -c1-64)"
  grep -E "\"path\":\"$s/@METHOD@/a@A@/(HEADER\.json|INDEX\.jsonl|LAUNCHES\.jsonl|RUNS\.jsonl)\"" "$M" | sed "s/^/MAN $s /"
done
echo "PIN $(sha256sum < "$W/@GATES@/CODE_PIN.json" | cut -c1-64)"
(cd "$T/code" && sha256sum admission.py chain.sh cl308_common.py cl308_config.json cl308_consumer.py cl308_cpu.py cl308_forward.py cl308_gpu.py cl308_kernel.py cl308_trace.py denial_test.py inspect_roster.py sandbox.sh stage.sh tests/__init__.py tests/cl308_reference.py) | sed 's/^/CODE /'
echo "RC $(cat "$S/$STAGE.rc")"
grep -E " $STAGE (start|end) " "$S/stages.log" | tail -n 2 | sed 's/^/STAGE /'
L=$W/logs/$STAGE.log
echo "LOG_BAD $(grep -cE 'STOP:|Traceback' "$L")"
grep -E '\] \{"pos": ' "$L" | sed 's/^/LOG_RESULT /'
grep -E '^\[CL308 H5GUARD\] ' "$L" | sed 's/^\[CL308 H5GUARD\] /LOG_H5 /'
grep -F "\"argv\": [\"pos\", \"--seed\", \"@SEED@\", \"--method\", \"@METHOD@\", \"--a\", \"@A@\"]" "$S/H5GUARD.jsonl" | sed 's/^/H5 /'
echo "H5_ALL $(wc -l < "$S/H5GUARD.jsonl") $(grep -v -c '"h5_open_refused": 0, "h5py_file_calls": 0' "$S/H5GUARD.jsonl")"
grep -F "\"stage\": \"$STAGE\"" "$S/admission.jsonl" | grep -F '"kind": "entry"' | tail -n 1 | grep -oE '"verdict": "[a-z]+"|"free_mib": [0-9]+|"uuid": "[^"]+"|"pid": [0-9]+|"user": "[^"]+"|"mib": [0-9]+|"training": (true|false)|"cl286": (true|false)|"cl308": (true|false)' | tr '\n' ' ' | sed 's/^/ADMIT /'
echo
echo "MONITOR $(grep -c -F "\"stage\": \"$STAGE\"" "$S/monitor.jsonl") $(grep -F "\"stage\": \"$STAGE\"" "$S/monitor.jsonl" | grep -c -F '"reasons": []')"
echo "CHAIN_OUT $(stat -c %s "$S/chain_W2B.out")"
echo "STOPS $(ls "$S" | grep -cE '^STOP|^YIELD')"
echo "HOME_AVAIL $(df -B1 --output=avail /home | tail -n 1 | tr -d ' ')"
echo "GUARD_GZ $(grep '"event": "guard' "$T/ctl/w2_launcher/armed/CHECKS.jsonl" | gzip -c | base64 -w0)"
echo "=== end"
