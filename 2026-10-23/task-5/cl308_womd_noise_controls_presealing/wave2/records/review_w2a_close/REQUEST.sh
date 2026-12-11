nvidia-smi --query-gpu=index,uuid,memory.free --format=csv,noheader
# CL477 wave 2: end of chain W2A (V, pin, pin check) and the launcher decision, printed for a local check.  Read-only.
# Per-window values stay on 241: of the V record file only its digest and line counts are printed.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; S=$W/status; G=$W/gates; A=$T/ctl/w2_launcher/armed
b() { echo "FILE $1 $(sha256sum < "$2" | cut -c1-64) $(base64 -w0 "$2")"; }
echo "NOW $(date -Ins)"
for s in v_20261008 pin_w2 pincheck_w2; do
  echo "RC_$s $(cat "$S/$s.rc")"
  grep -E " $s (start|end)" "$S/stages.log" | sed "s/^/STAGE_$s /"
  sed "s/^/LOG_$s /" "$W/logs/$s.log"
done
b V "$G/GATE_V_20261008.json"
b PIN "$G/CODE_PIN.json"
b DECISION "$A/DECISION.json"
b PLAN "$T/ctl/plan_W2B.txt"
for n in ROSTER P T U K PSEUDOTRUTH R_20261006 R_20261007 V_20261006 V_20261007 R_20261008 V_20261008; do
  echo "GATE $n $(sha256sum < "$G/GATE_$n.json" | cut -c1-64)"
done
R=$G/V_20261008.jsonl
echo "VREC sha $(sha256sum < "$R" | cut -c1-64)"
echo "VREC lines $(wc -l < "$R")"
echo "VREC distinct $(grep -oE '"scenario_id": *"[^"]+"' "$R" | sort -u | wc -l)"
echo "VREC equal $(grep -cE '"equal": *true' "$R")"
echo "VREC deleted $(grep -cE '"deleted": *true' "$R")"
echo "VREC aligned $(grep -cE '"keys_aligned": *true' "$R")"
echo "VREC nodiff $(grep -cE '"field_diff": *\[\]' "$R")"
echo "VTMP $(find "$W/vtmp/20261008" -type f | wc -l)"
(cd "$T/code" && sha256sum admission.py chain.sh cl308_common.py cl308_config.json cl308_consumer.py cl308_cpu.py cl308_forward.py cl308_gpu.py cl308_kernel.py cl308_trace.py denial_test.py inspect_roster.py sandbox.sh stage.sh tests/__init__.py tests/cl308_reference.py) | sed 's/^/CODE /'
sed 's/^/H5 /' "$S/H5GUARD.jsonl"
grep -E "chain (start|done|halted)|chain W2B starts" "$S/stages.log" | sed 's/^/CHAIN /'
echo "CHECKS_GZ $(gzip -c "$A/CHECKS.jsonl" | base64 -w0)"
echo "LAUNCHER_SHA $(sha256sum < "$T/ctl/w2_launcher/cl308_w2_launcher.py" | cut -c1-64)"
echo "STOPS $(ls "$S" | grep -cE '^STOP|^YIELD')"
echo "HOME_AVAIL $(df -B1 --output=avail /home | tail -n 1 | tr -d ' ')"
echo "ADMISSION $(tail -n 1 "$S/admission.jsonl")"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader | while IFS=', ' read -r u p m unit; do
  echo "GPUPROC $u pid=$p mib=$m user=$(ps -o user:20= -p "$p") cmd=$(tr '\0' ' ' 2>/dev/null < "/proc/$p/cmdline" | cut -c1-140)"
done
echo "=== end"
