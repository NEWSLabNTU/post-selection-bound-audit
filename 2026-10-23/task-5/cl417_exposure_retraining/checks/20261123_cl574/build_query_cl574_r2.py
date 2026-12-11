"""CL574 section 3: build the one read-only query for 241 from the approved files, so that nothing in it is copied by hand.

Taken from files (each checked by SHA first):
  install_watch4_241.sh (cd256a0e...)   lines 19-21, v3's three installed scripts with their SHAs (the V3_SHA_EOF here-document)
  start_241_my_cl526.sh (fd95500e...)   line 9 (PY); the 15 rebuild_cl526_01 lines of the PRE_EOF here-document (lines 136-152)
  cpu_probe.py (3454b2a1...)             embedded byte for byte as the probe's standard input, and once more for a SHA taken on 241
Writes one new file (OUT, which must not exist).  Sends nothing.  Applies ssh_log.py's own DENY and rm rules to the result.
r2 (rehearsal/FIX_r3_REASON.md): the reader's out() takes `tag`, not `kind` (r1's TypeError in rehearsal_02); show_argv writes a newline
inside an argv element as the two characters \\n.  Supersedes build_query_cl574.py, which stays.

usage: python -I -B build_query_cl574_r2.py OUT"""
import hashlib, importlib.util, re, sys

C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
INST, START, PROBE = C + 'package_my/install_watch4_241.sh', C + 'package_my/start_241_my_cl526.sh', C + 'package_my/cpu_probe.py'
WRAPPER = 'D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py'
WANT = {INST: 'cd256a0e750cc78e1fb0b34f6170e140481c28a9532ab236d8d9261aa953ad0d',
        START: 'fd95500e61211271b5fca61d307656300a1d72bf92863b0ef5ab682b3e6b4119',
        PROBE: '3454b2a147f80ef95103e78af9ea32d957f1bfaf9486a665eb28208a263e168d',
        WRAPPER: 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'}
# The ruling's pattern (CL574 section 3 C), the same text as in judge_query_cl574.py, which reads it from the ruling and compares.
PATTERN = r'^(OMP_|MKL_|KMP_|GOMP_|OPENBLAS_|NUMEXPR_|VECLIB_|BLIS_|TORCH|PYTORCH_|CUDA|CUBLAS_|NVIDIA_|LD_|PYTHON|MALLOC_|HDF5_|LC_)|^(TMPDIR|TZ|LANG|PATH|HOME|SHELL)$'
sha = lambda b: hashlib.sha256(b).hexdigest()
out = sys.argv[1]
raw = {}
for p, h in WANT.items():
    with open(p, 'rb') as f:
        raw[p] = f.read()
    if sha(raw[p]) != h:
        sys.exit('STOP: %s is not %s' % (p, h))


def heredoc(text, marker):
    m = re.search(r"<<'%s'\n(.*?)\n%s\n" % (marker, marker), text, re.S)
    if not m or text.count("<<'%s'" % marker) != 1:
        sys.exit('STOP: here-document %s' % marker)
    return m.group(1).split('\n')


inst = raw[INST].decode('utf-8')
start = raw[START].decode('utf-8')
v3 = heredoc(inst, 'V3_SHA_EOF')
if len(v3) != 3 or inst.split('\n')[18:21] != v3:
    sys.exit('STOP: v3 lines are not install:19-21')
pre = heredoc(start, 'PRE_EOF')
if start.split('\n')[135:151] != pre:
    sys.exit('STOP: PRE_EOF is not start:136-151')
rb = [ln for ln in pre if '/home/thsxw/cl417_exposure/rebuild_cl526_01/' in ln]
if len(rb) != 15 or len(pre) - len(rb) != 1 or not re.fullmatch(r'[0-9a-f]{64}  /home/thsxw/cl417_exposure/ctl/watch4/cpu_probe\.py', [ln for ln in pre if ln not in rb][0]):
    sys.exit('STOP: not 15 rebuild lines plus the probe line')
py_line = start.split('\n')[8]
m = re.fullmatch(r'PY=(/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python)', py_line)
if not m:
    sys.exit('STOP: start:9 is not the PY line')
py = m.group(1)
probe = raw[PROBE].decode('utf-8')
if not probe.endswith('\n'):
    sys.exit('STOP: the probe does not end with a newline')

ENV_READER = '''import hashlib, json, re, sys
PAT = re.compile(r'%s')


def out(tag, **kw):
    print(tag + ' ' + json.dumps(kw, sort_keys=True), flush=True)


for spec in sys.argv[1:]:
    label, _, pid = spec.partition('=')
    if not pid.isdigit():
        out('C_ENV', label=label, pid=pid, status='none')
        continue
    try:
        with open('/proc/%%s/environ' %% pid, 'rb') as f:
            raw = f.read()
    except FileNotFoundError:
        out('C_ENV', label=label, pid=pid, status='gone')
        continue
    except OSError as e:
        out('C_ENV', label=label, pid=pid, status='error', error='%%s errno=%%s' %% (type(e).__name__, e.errno))
        continue
    items = raw.split(b'\\0')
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
            out('C_VAR', label=label, i=i, name=name, kind='sha256', sha256=hashlib.sha256(v).hexdigest())''' % PATTERN

TEMPLATE = r'''nvidia-smi < /dev/null
echo "Q_NVSMI_RC=$?"
# CL574 section 3 (CL417 step 4, M_Y): the one read-only query on 241.  Built by build_query_cl574_r2.py; sent once by send_one.py.
# Read-only: it creates or changes no file on 241, signals no process and leaves none behind (the probe ends within its 300 s limit).
# Every external command reads /dev/null or a here-document, so none of them can take the rest of this script from bash's standard input.
export LC_ALL=C
set -u
H=/home/thsxw/cl417_exposure
X=$H/mx_r2
W=$H/ctl/watch4
PY=__PY__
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
__V3__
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
__RB__
RB_SHA_EOF
echo "B1_RC|${PIPESTATUS[0]}"

echo "== B2 the CPU probe as start:157 runs it, with cpu_probe.py's bytes on standard input"
echo "B2_PY|$PY"
sha256sum - <<'CPU_PROBE_SHA_EOF' | cut -c1-64 | sed 's/^/B2_SENT_SHA|/'
__PROBE__CPU_PROBE_SHA_EOF
echo "B2_BEGIN"
t0=$(date +%s%N < /dev/null)
timeout 300 env -u ATEN_CPU_CAPABILITY -u MKL_CBWR CUDA_VISIBLE_DEVICES= "$PY" -B -I - <<'CPU_PROBE_EOF'
__PROBE__CPU_PROBE_EOF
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
__ENVREADER__
ENV_READER_EOF
echo "C_ENV_READER_RC|$?"
attrs job 3011940
attrs entry 3012027
if [ "$worker" != none ]; then attrs worker "$worker"; fi
attrs shell_extra $$
echo "Q_END"
'''

for marker, body in (('V3_SHA_EOF', '\n'.join(v3)), ('RB_SHA_EOF', '\n'.join(rb)), ('CPU_PROBE_EOF', probe), ('ENV_READER_EOF', ENV_READER)):
    if any(ln == marker or ln.startswith(marker) for ln in body.split('\n')) or len(body.encode()) > 4000:
        sys.exit('STOP: here-document body for %s contains its marker or is above 4,000 bytes' % marker)
text = (TEMPLATE.replace('__PY__', py).replace('__V3__', '\n'.join(v3)).replace('__RB__', '\n'.join(rb))
        .replace('__PROBE__', probe).replace('__ENVREADER__', ENV_READER))
if re.search(r'__(PY|V3|RB|PROBE|ENVREADER)__', text):
    sys.exit('STOP: a placeholder is left')
data = text.encode('ascii')
if text.count(probe) != 2:
    sys.exit('STOP: the probe is not embedded twice')
spec = importlib.util.spec_from_file_location('ssh_log', WRAPPER)
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
deny = sorted(set(m.group(0) for m in W.DENY.finditer(text)))
rms = W.RM.findall(text)
with open(out, 'xb') as f:
    f.write(data)
print('SOURCE install %s' % WANT[INST])
print('SOURCE start %s' % WANT[START])
print('PROBE_EMBEDDED sha256=%s bytes=%d (twice)' % (sha(probe.encode('utf-8')), len(probe.encode('utf-8'))))
print('V3_LINES %d' % len(v3))
print('RB_LINES %d' % len(rb))
print('PY %s' % py)
print('WRAPPER_RULES deny=%s rm=%s' % (deny, rms))
print('QUERY %s bytes=%d sha256=%s' % (out, len(data), sha(data)))
sys.exit(0 if not deny and not rms else 4)
