nvidia-smi
# CL308 resume 4 (dispatch PROMPT_CL308_WAVE1_RESUME4 babba771...): sections 2-4.
#  a) deployed code = manifest_w1r3; the logs behind the six reused receipts mention neither unitraj nor h5py
#  b) deploy cl308_common.py (h5py: import allowed, use refused; BLOCKED = tensorflow, waymo) and sandbox.sh
#     (USER, LOGNAME, TORCHINDUCTOR_CACHE_DIR); manifest_w1r4; per-function digests vs deploy_s03 and w1r3
#  c) archive STOP_smoke (stage.sh / require() refuse to start while it exists)
#  d) smoke attempt __LABEL__ via stage.sh on the chosen card
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status; N=$T/ctl/w1r4_notes; N3=$T/ctl/w1r3_notes
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Ins
ps -o pid,args -u thsxw --no-headers | grep cl308 | grep -v grep && { echo "STOP: cl308 process running"; exit 3; }
echo "--- a) code = w1r3; logs of the six receipts"
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_w1r3.sha256" && echo code_is_w1r3 ) || { echo "STOP: deployed code differs from w1r3"; exit 3; }
for f in roster ptu k pseudo; do echo "$f.log unitraj=$(grep -ci 'unitraj' "$W/logs/$f.log") h5py=$(grep -ci 'h5py' "$W/logs/$f.log") blocked=$(grep -c 'is blocked' "$W/logs/$f.log")"; done
grep -il 'unitraj\|h5py\|is blocked' "$W/logs/roster.log" "$W/logs/ptu.log" "$W/logs/k.log" "$W/logs/pseudo.log" && { echo "STOP: a reused receipt's log mentions unitraj / h5py"; exit 3; }
echo "--- b) deploy"
mkdir "$N" || { echo "notes dir exists"; exit 3; }
echo "__COMMON_B64__" | base64 -d > "$N/cl308_common_w1r4.py"
echo "__SANDBOX_B64__" | base64 -d > "$N/sandbox_w1r4.sh"
printf '%s  %s\n%s  %s\n' __COMMON_SHA__ "$N/cl308_common_w1r4.py" __SANDBOX_SHA__ "$N/sandbox_w1r4.sh" | sha256sum -c || exit 3
cp -p "$C/cl308_common.py" "$N/cl308_common_w1r3.py"; cp -p "$C/sandbox.sh" "$N/sandbox_s03.sh"
diff -u "$N/cl308_common_w1r3.py" "$N/cl308_common_w1r4.py" > "$N/cl308_common_w1r4.diff"
diff -u "$N/sandbox_s03.sh" "$N/sandbox_w1r4.sh" > "$N/sandbox_w1r4.diff"; cat "$N/sandbox_w1r4.diff"
sha256sum "$N"/*.diff
chmod u+w "$C" "$C/cl308_common.py" "$C/sandbox.sh"
cp "$N/cl308_common_w1r4.py" "$C/cl308_common.py" && cp "$N/sandbox_w1r4.sh" "$C/sandbox.sh"
chmod a-w "$C/cl308_common.py" "$C/sandbox.sh" "$C"; chmod a+x "$C/sandbox.sh"
cat > "$T/ctl/manifest_w1r4.sha256" <<'MAN'
__MANIFEST__
MAN
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_w1r4.sha256" && echo code_is_w1r4 ) || { echo "STOP: deployed code check failed"; exit 3; }
ls -l "$C/sandbox.sh" "$C/cl308_common.py"
sha256sum "$T/ctl/manifest_w1r4.sha256"
$P -I -B "$N3/func_digests.py" "$N3/cl308_common_s03.py" "$C/cl308_common.py" > "$N/FUNC_DIGESTS_vs_s03.json"
$P -I -B "$N3/func_digests.py" "$N/cl308_common_w1r3.py" "$C/cl308_common.py" > "$N/FUNC_DIGESTS_vs_w1r3.json"
grep -A3 '"changed"' "$N/FUNC_DIGESTS_vs_s03.json" | tr -d '\n'; echo; grep -A3 '"changed"' "$N/FUNC_DIGESTS_vs_w1r3.json" | tr -d '\n'; echo
echo "module-level diff vs deploy_s03 (outside install_guards):"; diff "$N3/cl308_common_s03.py" "$C/cl308_common.py" | grep -E '^[<>] (BLOCKED|THREAD_VARS|[A-Z_]+ =)' || true
echo "__SMOKE_B64__" | base64 -d > "$W/smoke/cl308_smoke_w1r4.py"
echo "__SUM_B64__" | base64 -d > "$N/smoke_summary.py"
sha256sum "$W/smoke/cl308_smoke_w1r4.py" "$N/smoke_summary.py"
echo "--- c) archive STOP_smoke"
mv "$S/STOP_smoke" "$N/STOP_smoke"
for f in smoke.rc smoke.start smoke.end smoke.pid smoke_diag.rc smoke_diag.start smoke_diag.end smoke_diag.pid; do [ -e "$S/$f" ] && mv "$S/$f" "$N/$f.w1r3"; done
echo "$(date -Ins) STOP_smoke (w1r3) archived: the RESUME4 changes (h5py use-guard; USER/LOGNAME/TORCHINDUCTOR_CACHE_DIR) address both causes; the smoke is redone before any long stage" > "$N/NOTE_STOP_smoke.txt"
echo "$(date -Ins) RESUME4: cl308_common.py (h5py use-guard) and sandbox.sh (env) deployed; STOP_smoke archived to ctl/w1r4_notes; smoke __LABEL__ starts" >> "$S/stages.log"
echo "--- d) card and smoke __LABEL__"
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
GPU=$($P -I -B "$N3/choose_card.py"); echo "chosen card $GPU"; [ "$GPU" = NONE ] && { echo "STOP: no card"; exit 3; }
echo "$GPU" > "$T/ctl/card_w1r4.txt"
"$C/stage.sh" smoke___LABEL__ "gpu:$GPU" 0 -I -B "$W/smoke/cl308_smoke_w1r4.py" __LABEL__; SRC=$?
echo "smoke rc $SRC"
tail -n 6 "$W/logs/smoke___LABEL__.log" | cut -c1-400
sha256sum "$W/smoke/SMOKE_RESULT___LABEL__.json"
$P -I -B "$N/smoke_summary.py" "$W/smoke/SMOKE_RESULT___LABEL__.json"
tail -n 3 "$S/H5GUARD.jsonl" 2>/dev/null
ls "$S" | grep STOP
date -Ins
echo === end
