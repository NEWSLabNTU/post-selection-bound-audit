nvidia-smi
# CL308 resume 3 (dispatch PROMPT_CL308_WAVE1_RESUME3 13ae51e7...): sections 1-3.
#  a) deployed code still equals deploy_s03 (stop otherwise); no "is blocked" in the logs of the six receipts (stop otherwise)
#  b) deploy the one permitted change (cl308_common.py install_guards) + new manifest; per-function digest comparison
#  c) archive STOP_r_20261006 and the failed r_20261006 state with a note
#  d) guard check + real-mode smoke (R, V, POS N1 a0; seed 20261006) via stage.sh in the sandbox on the chosen card
#  e) if the smoke passed: write work/gates/GUARD_CHANGE_RECORD.json
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status; N=$T/ctl/w1r3_notes
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Ins
ps -o pid,args -u thsxw --no-headers | grep cl308 | grep -v grep && { echo "STOP: cl308 process running"; exit 3; }
echo "--- a) code still deploy_s03"
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_s03.sha256" && echo code_is_deploy_s03 ) || { echo "STOP: deployed code differs"; exit 3; }
echo "--- a) 'is blocked' in the logs behind the six reused receipts"
for f in "$W/logs/roster.log" "$W/logs/ptu.log" "$W/logs/k.log" "$W/logs/pseudo.log"; do echo "$f count=$(grep -c 'is blocked' "$f") sha=$(sha256sum "$f" | cut -c1-16)"; done
grep -l 'is blocked' "$W/logs/roster.log" "$W/logs/ptu.log" "$W/logs/k.log" "$W/logs/pseudo.log" && { echo "STOP: a reused receipt's log mentions 'is blocked'"; exit 3; }
grep -o '"started": "[^"]*"' $W/gates/GATE_ROSTER.json $W/gates/GATE_P.json $W/gates/GATE_T.json $W/gates/GATE_U.json $W/gates/GATE_K.json $W/gates/GATE_PSEUDOTRUTH.json
echo "--- b) deploy"
mkdir "$N" || { echo "notes dir exists"; exit 3; }
echo "__COMMON_B64__" | base64 -d > "$N/cl308_common_w1r3.py"
echo "fcbd82b09092b72cdb7064d49103a420e0b5f4ddee5717ab9492ecdef7450e33  $N/cl308_common_w1r3.py" | sha256sum -c || exit 3
cp -p "$C/cl308_common.py" "$N/cl308_common_s03.py"
diff -u "$N/cl308_common_s03.py" "$N/cl308_common_w1r3.py" > "$N/cl308_common.diff"; cat "$N/cl308_common.diff"
chmod u+w "$C" "$C/cl308_common.py" && cp "$N/cl308_common_w1r3.py" "$C/cl308_common.py" && chmod a-w "$C/cl308_common.py" "$C"
cat > "$T/ctl/manifest_w1r3.sha256" <<'MAN'
__MANIFEST__
MAN
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_w1r3.sha256" && echo code_is_w1r3 ) || { echo "STOP: deployed code check failed"; exit 3; }
sha256sum "$T/ctl/manifest_w1r3.sha256"
mkdir -p "$W/smoke"
echo "__SMOKE_B64__" | base64 -d > "$W/smoke/cl308_smoke.py"
echo "__FD_B64__" | base64 -d > "$N/func_digests.py"
echo "__REC_B64__" | base64 -d > "$N/write_guard_record.py"
echo "__CARD_B64__" | base64 -d > "$N/choose_card.py"
sha256sum "$W/smoke/cl308_smoke.py" "$N/func_digests.py" "$N/write_guard_record.py" "$N/choose_card.py"
$P -I -B "$N/func_digests.py" "$N/cl308_common_s03.py" "$C/cl308_common.py" > "$N/FUNC_DIGESTS.json"
grep -A3 '"changed"' "$N/FUNC_DIGESTS.json"; grep '"n_units"' "$N/FUNC_DIGESTS.json"
echo "--- c) archive the R stop"
mv "$S/STOP_r_20261006" "$N/STOP_r_20261006"
for f in r_20261006.rc r_20261006.start r_20261006.end r_20261006.pid chain_B3.out; do mv "$S/$f" "$N/$f.w1r2"; done
mv "$W/logs/r_20261006.log" "$N/r_20261006.log.w1r2"
echo "$(date -Ins) r_20261006 (w1r2) rc 3: ImportError from the old tensorflow block in _Blocker.find_spec during torch's find_spec probe; fixed by the permitted install_guards change (dispatch RESUME3 13ae51e7...); STOP archived" > "$N/NOTE_r_20261006.txt"
echo "$(date -Ins) RESUME3: cl308_common.py install_guards change deployed (fcbd82b0...); STOP_r_20261006 archived to ctl/w1r3_notes" >> "$S/stages.log"
echo "--- d) card and smoke"
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
GPU=$($P -I -B "$N/choose_card.py")
echo "chosen card $GPU"; [ "$GPU" = NONE ] && { echo "STOP: no card with >= 8192 MiB"; exit 3; }
echo "$GPU" > "$T/ctl/card_w1r3.txt"
"$C/stage.sh" smoke "gpu:$GPU" 0 -I -B "$W/smoke/cl308_smoke.py"; SRC=$?
echo "smoke rc $SRC"
tail -n 8 "$W/logs/smoke.log" | cut -c1-400
[ -f "$W/smoke/SMOKE_RESULT.json" ] && sha256sum "$W/smoke/SMOKE_RESULT.json"
$P -I -B "$N/write_guard_record.py" summary
[ "$SRC" = 0 ] || { echo "STOP: smoke did not pass"; exit 3; }
echo "--- e) GUARD_CHANGE_RECORD"
$P -I -B "$N/write_guard_record.py" write
date -Ins
echo === end
