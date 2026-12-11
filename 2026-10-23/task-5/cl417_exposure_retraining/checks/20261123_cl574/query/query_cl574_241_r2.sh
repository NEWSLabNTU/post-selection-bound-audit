nvidia-smi < /dev/null
echo "Q_NVSMI_RC=$?"
# CL574 section 3 (CL417 step 4, M_Y): the one read-only query on 241.  Built by build_query_cl574_r2.py; sent once by send_one.py.
# Read-only: it creates or changes no file on 241, signals no process and leaves none behind (the probe ends within its 300 s limit).
# Every external command reads /dev/null or a here-document, so none of them can take the rest of this script from bash's standard input.
export LC_ALL=C
set -u
H=/home/thsxw/cl417_exposure
X=$H/mx_r2
W=$H/ctl/watch4
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
MXJOB=$X/code/job_formal_local.py
MXENTRY=$X/code/train_entry.py
echo "Q_BEGIN cl574 date=$(date -Is < /dev/null) host=$(hostname < /dev/null) shell_pid=$$ bash=$BASH_VERSION"
argv_has() {  # PID PATH: a process of this account with an argv element equal to PATH
  local -a words=()
  local word
  case $1 in ''|*[!0-9]*) return 1;; esac
  [ -O "/proc/$1" ] || return 1
  mapfile -d '' -t words 2> /dev/null < "/proc/$1/cmdline" || return 1
  for word in "${words[@]}"; do
    if [ "$word" = "$2" ]; then return 0; fi
  done
  return 1
}
show_argv() {  # LABEL PID: the argv, tab-joined
  local -a words=()
  if mapfile -d '' -t words 2> /dev/null < "/proc/$2/cmdline"; then
    local IFS=$'\t'
    local joined="${words[*]}"
    echo "$1|$2|${joined//$'\n'/\\n}"
  else
    echo "$1|$2|unreadable"
  fi
}
attrs() {  # LABEL PID: limits, CPU affinity, signal masks, nice, oom_score_adj, cgroup, I/O class (ionice -p only reads)
  if [ ! -d "/proc/$2" ]; then echo "C_ATTR|$1|$2|gone"; return 0; fi
  echo "C_ATTR|$1|$2|nice|$(ps -o ni= -p "$2" < /dev/null | tr -d ' ')"
  echo "C_ATTR|$1|$2|oom_score_adj|$(cat "/proc/$2/oom_score_adj" 2>&1 < /dev/null)"
  grep -E '^(Cpus_allowed_list|SigIgn|SigBlk):' "/proc/$2/status" 2>&1 < /dev/null | sed "s/^/C_ATTR|$1|$2|status|/"
  sed "s/^/C_ATTR|$1|$2|cgroup|/" "/proc/$2/cgroup" 2>&1 < /dev/null
  echo "C_ATTR|$1|$2|ionice|$(ionice -p "$2" 2>&1 < /dev/null)"
  sed "s/^/C_ATTR|$1|$2|limits|/" "/proc/$2/limits" 2>&1 < /dev/null
}

echo "== A1 GPU 1's processes and their owners' uid"
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total --format=csv,noheader,nounits < /dev/null | sed 's/^/A1_GPU|/'
apps=$(nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader,nounits < /dev/null)
echo "A1_APPS_RC|$?"
while IFS= read -r line; do
  [ -n "$line" ] || continue
  bus=${line%%,*}
  rest=${line#*,}
  rest=${rest# }
  pid=${rest%%,*}
  mem=${rest#*,}
  mem=${mem# }
  [ "$bus" = 00000000:04:00.0 ] || continue
  owner=$(stat -c %u "/proc/$pid" 2> /dev/null < /dev/null) || owner=gone
  echo "A1_PROC|$pid|$mem|$owner"
done <<< "$apps"

echo "== A2 what install:14-24 tests"
echo "A2_NICE|$(nice < /dev/null)"
if [ -e "$W" ]; then echo "A2_WATCH4|present"; else echo "A2_WATCH4|absent"; fi
me=$(id -un < /dev/null)
found=$(pgrep -u "$me" -f watch_241 < /dev/null)
echo "A2_PGREP_RC|$?|user=$me"
for p in $found; do show_argv A2_PGREP_HIT "$p"; done
for p in my_r2/code my_r2/runtime my_r2/prestart smoke/my_r2_b2 smoke/my_r2_b3; do
  if [ -e "$H/$p" ]; then echo "A2_PATH|$p|present"; else echo "A2_PATH|$p|absent"; fi
done
sha256sum -c - 2>&1 <<'V3_SHA_EOF' | sed 's/^/A2_V3|/'
7ece89f9e6b8370370a99364816fd0e8241cf5a361d61454051a81c56f94302c  /home/thsxw/cl417_exposure/ctl/watch3/scripts/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh
68b5b75248b2c90504f38a7c4ea7b64c8ced3ca44f0cdc7f262da96644bb65e4  /home/thsxw/cl417_exposure/ctl/watch3/scripts/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/start_241.sh
7f7dc4f901621da1a1ccff2ad44bb83d8d1206403f3374f87ae737a020f8b418  /home/thsxw/cl417_exposure/ctl/watch3/scripts/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/start_241.sh
V3_SHA_EOF
echo "A2_V3_RC|${PIPESTATUS[0]}"

echo "== A3 space"
echo "A3_DF|$(df -B1 --output=avail /home/thsxw < /dev/null | tail -n 1 | tr -d ' ')"

echo "== A4 M_X"
if argv_has 3011940 "$MXJOB"; then echo "A4_JOB|alive"; else echo "A4_JOB|gone"; fi
show_argv A4_JOB_ARGV 3011940
if argv_has 3012027 "$MXENTRY"; then echo "A4_ENTRY|alive"; else echo "A4_ENTRY|gone"; fi
if [ -e "$X/code/job/terminal.json" ] || [ -L "$X/code/job/terminal.json" ]; then echo "A4_TERMINAL|present"; else echo "A4_TERMINAL|absent"; fi

echo "== B1 the 15 rebuild_cl526_01 lines of start:136-152"
sha256sum -c - 2>&1 <<'RB_SHA_EOF' | sed 's/^/B1|/'
76178c94bd47d60ef4dd0a0ed381128a0b7295c3243a15ab56b9fcd0321fe930  /home/thsxw/cl417_exposure/rebuild_cl526_01/bin/diag_init.py
7127b59b35c60d44af221d14d8f43ce7e69fcec339743a439a1c75fedeea6d81  /home/thsxw/cl417_exposure/rebuild_cl526_01/inputs/my.json
98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_budget.py
c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_checkpoint.py
b76d053c8725f068c0e6c4022af6288f42412d81a385d31d651454abce8a5d6d  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_config.py
62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_determinism.py
9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_env.py
efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_launcher.py
5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_ledger.py
eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_lr_adapter.py
3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_samples.py
6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_stop.py
69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_verification.py
71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/lineage_check.py
a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/train_entry.py
RB_SHA_EOF
echo "B1_RC|${PIPESTATUS[0]}"

echo "== B2 the CPU probe as start:157 runs it, with cpu_probe.py's bytes on standard input"
echo "B2_PY|$PY"
sha256sum - <<'CPU_PROBE_SHA_EOF' | cut -c1-64 | sed 's/^/B2_SENT_SHA|/'
"""CL526 (a): the two CPU dispatch variables and the capability torch reports, in the interpreter that will run the entry.  Prints one line."""
import os
import sys

import torch

state = ['%s=%s' % (k, 'set:%r' % os.environ[k] if k in os.environ else 'unset') for k in ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')]
print(' '.join(state + ['cpu_capability=%s' % torch.backends.cpu.get_cpu_capability(), 'torch=%s' % torch.__version__, 'interpreter=%s' % os.path.realpath(sys.executable)]))
CPU_PROBE_SHA_EOF
echo "B2_BEGIN"
t0=$(date +%s%N < /dev/null)
timeout 300 env -u ATEN_CPU_CAPABILITY -u MKL_CBWR CUDA_VISIBLE_DEVICES= "$PY" -B -I - <<'CPU_PROBE_EOF'
"""CL526 (a): the two CPU dispatch variables and the capability torch reports, in the interpreter that will run the entry.  Prints one line."""
import os
import sys

import torch

state = ['%s=%s' % (k, 'set:%r' % os.environ[k] if k in os.environ else 'unset') for k in ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')]
print(' '.join(state + ['cpu_capability=%s' % torch.backends.cpu.get_cpu_capability(), 'torch=%s' % torch.__version__, 'interpreter=%s' % os.path.realpath(sys.executable)]))
CPU_PROBE_EOF
rc=$?
t1=$(date +%s%N < /dev/null)
echo "B2_END|rc=$rc|elapsed_ms=$(( (t1 - t0) / 1000000 ))"

echo "== C environment and process state while M_X v2 lives"
children=$(pgrep -P 3012027 < /dev/null)
echo "C_CHILDREN|"$children
worker=none
for c in $children; do
  if argv_has "$c" "$MXENTRY"; then worker=$c; break; fi
done
echo "C_WORKER|$worker"
python3 -I -B - job=3011940 entry=3012027 "worker=$worker" "shell=$$" <<'ENV_READER_EOF'
import hashlib, json, re, sys
PAT = re.compile(r'^(OMP_|MKL_|KMP_|GOMP_|OPENBLAS_|NUMEXPR_|VECLIB_|BLIS_|TORCH|PYTORCH_|CUDA|CUBLAS_|NVIDIA_|LD_|PYTHON|MALLOC_|HDF5_|LC_)|^(TMPDIR|TZ|LANG|PATH|HOME|SHELL)$')


def out(tag, **kw):
    print(tag + ' ' + json.dumps(kw, sort_keys=True), flush=True)


for spec in sys.argv[1:]:
    label, _, pid = spec.partition('=')
    if not pid.isdigit():
        out('C_ENV', label=label, pid=pid, status='none')
        continue
    try:
        with open('/proc/%s/environ' % pid, 'rb') as f:
            raw = f.read()
    except FileNotFoundError:
        out('C_ENV', label=label, pid=pid, status='gone')
        continue
    except OSError as e:
        out('C_ENV', label=label, pid=pid, status='error', error='%s errno=%s' % (type(e).__name__, e.errno))
        continue
    items = raw.split(b'\0')
    if items and items[-1] == b'':
        items.pop()
    out('C_ENV', label=label, pid=pid, status='read', count=len(items))
    for i, item in enumerate(items):
        n, eq, v = item.partition(b'=')
        name = n.decode('utf-8', 'surrogateescape')
        if not eq:
            out('C_VAR', label=label, i=i, name=name, kind='no_equals')
        elif PAT.search(name):
            out('C_VAR', label=label, i=i, name=name, kind='plain', value=v.decode('utf-8', 'surrogateescape'))
        else:
            out('C_VAR', label=label, i=i, name=name, kind='sha256', sha256=hashlib.sha256(v).hexdigest())
ENV_READER_EOF
echo "C_ENV_READER_RC|$?"
attrs job 3011940
attrs entry 3012027
if [ "$worker" != none ]; then attrs worker "$worker"; fi
attrs shell_extra $$
echo "Q_END"
