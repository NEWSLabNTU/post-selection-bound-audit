nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total --format=csv,noheader
# CL534 section 3 and note 02 A: one read-only query of 241.  It prints raw values and judges nothing.
# No file is written, nothing is signalled, nothing is started that stays.  No here-document (bash may back one with a temporary file).
# Every path is named; the only process lookups are named PIDs and the exact pgrep that the installer will run.
export LC_ALL=C
H=/home/thsxw/cl417_exposure
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
V3=$H/ctl/watch3/scripts/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh
RB=$H/rebuild_cl526_01
echo "AT|$(date -Is)|$(hostname)|uid=$(id -u)|user=$(id -un)"
echo "@@ versions"
echo "BASH|$(readlink -f "$(command -v bash)")|$BASH_VERSION"
echo "PATH|$PATH"
echo "PYTHON3_WATCHER|$(command -v python3)|$(readlink -f "$(command -v python3)")|$(python3 --version 2>&1)"
echo "PYTHON_ENTRY_AND_PROBE|$PY|$(readlink -f "$PY")|$("$PY" --version 2>&1)"
for t in sha256sum grep sed stat readlink timeout env nice nohup setsid ps pgrep df base64 chmod mkdir cp head tail; do
  echo "TOOL|$t|$(command -v "$t")|$("$t" --version 2>&1 | head -n 1)"
done
echo "KERNEL|$(uname -r)"
echo "PROC_MOUNT|$(findmnt -no OPTIONS /proc)"
echo "@@ queries of the watcher and the start script"
echo "## watcher cards"
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total --format=csv,noheader,nounits
echo "## start script line 19"
nvidia-smi --id=1 --query-gpu=pci.bus_id --format=csv,noheader
echo "## start script line 20"
nvidia-smi --id=1 --query-gpu=memory.used --format=csv,noheader,nounits
echo "## start script line 21"
nvidia-smi --id=1 --query-gpu=memory.total --format=csv,noheader,nounits
echo "## start script line 22"
nvidia-smi --query-compute-apps=pid --format=csv,noheader
echo "## owners of those PIDs, as the watcher reads them"
nvidia-smi --query-compute-apps=pid --format=csv,noheader | while read -r p; do echo "APP|$p|$(stat -c '%u' "/proc/$p" 2>/dev/null)"; done
echo "## table"
nvidia-smi
echo "## start script line 27"
df -B1 --output=avail /home/thsxw | tail -1 | tr -d ' '
echo "@@ what the gate reads"
J=$(cat "$H/mx_r2/code/job/job.pid")
echo "MX_JOB_PID|$J|uid=$(stat -c %u "/proc/$J")|own_uid=$(id -u)|ni=$(ps -o ni= -p "$J" | tr -d ' ')"
echo "MX_ARGV_EXACT|$(tr '\0' '\n' < "/proc/$J/cmdline" | grep -cxF "$H/mx_r2/code/job_formal_local.py")"
echo "MX_JOB_DIR|$(stat -c '%a|%U|%F' "$H/mx_r2/code/job")"
echo "MX_TERMINAL|$(stat -c '%a|%s|%F' "$H/mx_r2/code/job/terminal.json" 2>&1)"
echo "@@ installer lines 14-24"
echo "NICE|$(nice)|shell_ni=$(ps -o ni= -p "$$" | tr -d ' ')"
echo "PS_FORMAT|$(ps -o pid,pgid,sid,etime,stat,cmd -p "$$" | head -n 1)"
pgrep -u "$(id -un)" -f watch_241 > /dev/null
echo "PGREP_WATCHER_RC|$?"
for p in my_r2/code my_r2/runtime my_r2/prestart smoke/my_r2_b2 smoke/my_r2_b3 ctl/watch4; do
  if [ -e "$H/$p" ]; then echo "PATH_STATE|$p|present"; else echo "PATH_STATE|$p|absent"; fi
done
for f in "$V3" "$H/ctl/watch3/scripts/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/start_241.sh" "$H/ctl/watch3/scripts/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/start_241.sh"; do
  echo "V3_SHA|$(sha256sum "$f")"
done
echo "@@ installer lines 403, 446, 450: the three pieces it cuts from the pinned script"
echo "PIECE|head130|$(head -n 130 "$V3" | sha256sum | cut -c1-64)"
echo "PIECE|sed131_7660|$(sed -n '131,7660p' "$V3" | sha256sum | cut -c1-64)"
echo "PIECE|tail7662|$(tail -n +7662 "$V3" | sha256sum | cut -c1-64)"
echo "@@ start script step 6b: the shell constructs, on named files"
state_of() { if [ -n "${!1+x}" ]; then printf 'set:%q' "${!1}"; else printf 'unset'; fi; }
echo "STATE_OF|HOME=$(state_of HOME)|ATEN_CPU_CAPABILITY=$(state_of ATEN_CPU_CAPABILITY)|MKL_CBWR=$(state_of MKL_CBWR)"
field() { grep '^DIAG ' "$RB/logs/my.out" | grep -o "\"$1\": \"\{0,1\}[^\",}]*" | sed "s/^\"$1\": \"\{0,1\}//"; }
for k in param_bytes_sha256 initial_model_state_sha256 torch_state_sha256 cpu_capability torch num_threads; do echo "FIELD|$k|$(field "$k")"; done
echo "PT_SHA|$(sha256sum < "$RB/runs/my/nocuda/initial_model_state.pt" | cut -c1-64)"
printf '%s  %s\n' 76178c94bd47d60ef4dd0a0ed381128a0b7295c3243a15ab56b9fcd0321fe930 "$RB/bin/diag_init.py" | sha256sum -c --quiet -
echo "SHA_C_QUIET_RC|$?"
true | false
echo "PIPESTATUS|${PIPESTATUS[*]}"
echo "@@ query_end $(date -Is)"
