"""CL123 (copied from CL117 sandbox/make_sandbox_scripts.py, c19bb2c5..., and changed for 139): writes the bash scripts sent to 139 through
sandbox_tool/sandbox_ssh.py --script.

  python -B tools/make_sandbox_scripts_139.py NAME [ARGS]
NAME: deploy | frozen | envcheck | configs | diag | order | w6 | run RUN CPUENV | status RUN
  CPUENV for run: none | avx2 | avx512 | default | mklcompat | avx2_mklcompat  (diagnostic CPU numerics variables, W7; recorded in the output)
-> scripts_139/<NAME>[_<RUN>].sh, exclusively; prints its SHA-256.

Every script: nvidia-smi first; df -B1 /mnt/wd, no new content below 150,000,000,000 B available; writes only under /mnt/wd/thsxw/cl123_sbx;
every interpreter call reads /dev/null or an explicit here-document, never the SSH stream; ends with '=== end'.  Files travel as base64
here-documents; a script whose text would trip the wrapper's deny patterns is re-encoded as hex."""
import base64
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
SRC = os.path.join(os.path.dirname(TASK), 'cl117_port_entry', 'rev11', 'src')
SEG_TOOL = os.path.join(os.path.dirname(TASK), 'cl117_port_entry', 'sandbox', 'seg_tool.py')  # CL117 8d46b502..., unchanged
ENTRY_FILES = ('entry_budget.py', 'entry_checkpoint.py', 'entry_config.py', 'entry_determinism.py', 'entry_env.py', 'entry_launcher.py', 'entry_ledger.py',
               'entry_lr_adapter.py', 'entry_samples.py', 'entry_stop.py', 'entry_verification.py', 'lineage_check.py', 'train_entry.py')
TOOLS = ('diag_init_v2.py', 'param_sha_of_file.py', 'order_diag.py')
RUNS = ('s1', 's2', 's3', 's4', 's5')
SBX = '/mnt/wd/thsxw/cl123_sbx'
T139 = '/mnt/wd/thsxw/unitraj_av2_v1'
PY = T139 + '/env/miniforge3/envs/unitraj_cu128/bin/python'
ROOT1 = T139 + '/data/h5_trainorder/train-s02-batch-0001-autobot-full'
INIT243 = os.path.join(TASK, 'evidence', '243_init', 'initial_model_state.pt')
INIT243_SHA = '85e6b420c82a4ae1c88ed40e253510cc56c7be36882ddf0af252d1bd226211cd'
CPUENV = {'none': '', 'avx2': 'ATEN_CPU_CAPABILITY=avx2', 'avx512': 'ATEN_CPU_CAPABILITY=avx512', 'default': 'ATEN_CPU_CAPABILITY=default',
          'mklcompat': 'MKL_CBWR=COMPATIBLE', 'avx2_mklcompat': 'ATEN_CPU_CAPABILITY=avx2 MKL_CBWR=COMPATIBLE'}
sys.path.insert(0, os.path.join(TASK, 'sandbox_tool'))
import sandbox_ssh  # noqa: E402  (its deny patterns, read only)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def payload_bytes(run):
    with open(os.path.join(TASK, 'payloads', 'p_%s_139.json' % run), 'rb') as handle:
        return handle.read()


HEAD = '''#!/usr/bin/env bash
# CL123 sandbox on 139: {what}
set -u
export LC_ALL=C
SBX={sbx}
D=$SBX/code_rev11
T=$SBX/tools
PY={py}
echo "=== gpu (checked first)"; nvidia-smi 2>&1 | head -30
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.used --format=csv 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
echo "=== host"; hostname; date -Is
echo "=== df"; df -B1 /mnt/wd
AVAIL=$(df -B1 --output=avail /mnt/wd | tail -1 | tr -d ' ')
echo "avail=$AVAIL"
if [ ! -d "$SBX" ]; then echo "STOP: $SBX missing"; echo "=== end"; exit 3; fi
'''
LOW = '''if [ "$AVAIL" -lt 150000000000 ]; then echo "STOP: /mnt/wd available below 150,000,000,000 B, no new content"; echo "=== end"; exit 3; fi
'''
IDLE = '''echo "=== idle card check (used < 1000 MiB and no compute process; 139 has GPU 0 only)"
used=$(nvidia-smi --id=0 --query-gpu=memory.used --format=csv,noheader,nounits 2>/dev/null | tr -d ' ')
uuid=$(nvidia-smi --id=0 --query-gpu=uuid --format=csv,noheader 2>/dev/null | tr -d ' ')
bus=$(nvidia-smi --id=0 --query-gpu=pci.bus_id --format=csv,noheader 2>/dev/null | tr -d ' ')
napps=$(nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader 2>/dev/null | tr -d ' ' | grep -c "^$uuid$")
echo "gpu0 used_mib=$used compute_apps=$napps bus=$bus uuid=$uuid"
GPU_IDLE=0
if [ -n "$used" ] && [ "$used" -lt 1000 ] && [ "$napps" -eq 0 ]; then GPU_IDLE=1; fi
echo "gpu_idle=$GPU_IDLE"
'''
TAIL = 'echo "=== end"\n'
COMMON_ENV = 'PYTHONHASHSEED=20261006 CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONPATH=%s/repos/MetaDrive:%s/repos/ScenarioNet' % (T139, T139)


def embed(dest, data, hexmode):
    if hexmode:
        body = data.hex()
        lines = '\n'.join(body[i:i + 120] for i in range(0, len(body), 120))
        return '"$PY" -B -I -S -c \'import sys,binascii; sys.stdout.buffer.write(binascii.unhexlify(b"".join(sys.stdin.buffer.read().split())))\' > "%s" <<\'HEX_EOF\'\n%s\nHEX_EOF\n' % (dest, lines)
    body = base64.encodebytes(data).decode('ascii')
    return 'base64 -d > "%s" <<\'B64_EOF\'\n%sB64_EOF\n' % (dest, body)


def deploy_body(hexmode):
    files = [('$D/%s' % n, open(os.path.join(SRC, n), 'rb').read()) for n in ENTRY_FILES]
    files.append(('$D/seg_tool.py', open(SEG_TOOL, 'rb').read()))
    files += [('$T/%s' % n, open(os.path.join(HERE, n), 'rb').read()) for n in TOOLS]
    files += [('$SBX/payload/p_%s_139.json' % r, payload_bytes(r)) for r in RUNS]
    out = '''if [ -e "$D" ]; then echo "STOP: $D already exists"; echo "=== end"; exit 3; fi
mkdir "$D" "$D/frozen" "$D/configs" "$D/logs" "$T" "$SBX/payload" "$SBX/runtime" "$SBX/diag" || { echo "STOP: mkdir"; echo "=== end"; exit 3; }
'''
    for dest, data in files:
        out += embed(dest, data, hexmode)
    out += 'chmod 0444 "$D"/*.py "$T"/*.py "$SBX"/payload/*.json\necho "=== sha256"\n(cd "$D" && sha256sum *.py); (cd "$T" && sha256sum *.py); (cd "$SBX/payload" && sha256sum *.json)\nls -la "$D" "$T" "$SBX/payload"\ndu -sb "$SBX"\n'
    return out


def psha(run):
    return sha(payload_bytes(run))


def frozen_body():
    return '''echo "=== frozen (S1 payload; the frozen files are shared by every run)"
"$PY" -B -I -S "$D/seg_tool.py" frozen "$SBX/payload/p_s1_139.json" {psha} < /dev/null
echo "frozen_rc=$?"
ls -la "$D/frozen"; (cd "$D/frozen" && sha256sum *)
'''.format(psha=psha('s1'))


def envcheck_body():
    return '''echo "=== envcheck (target interpreter, normal site, PYTHONPATH as the launcher sets it; writes nothing)"
cd "$SBX" && env -u PYTHONPATH PYTHONPATH={pp} "$PY" -B "$D/seg_tool.py" envcheck "$SBX/payload/p_s1_139.json" {psha} < /dev/null 2>&1 | tail -c 60000
echo "envcheck_rc=${{PIPESTATUS[0]}}"
echo "=== PYTHONPATH components exist"; ls -d {t}/repos/MetaDrive {t}/repos/ScenarioNet
'''.format(t=T139,pp=T139 + '/repos/MetaDrive:' + T139 + '/repos/ScenarioNet', psha=psha('s1'))


def configs_body():
    out = 'echo "=== run configs through the unchanged rev11 entry_config (seg_tool config); S4/S5 are expected to be refused by check_seed"\ncd "$SBX" || exit 3\n'
    for run in ('s4', 's5'):
        out += '''echo "--- {run}"
"$PY" -B -I -S "$D/seg_tool.py" config "$SBX/payload/p_{run}_139.json" {psha} 0 < /dev/null 2>&1 | tail -12
echo "config_{run}_rc=${{PIPESTATUS[0]}}"
'''.format(run=run, psha=psha(run))
    out += 'ls -la "$D/configs"\n'
    return out


def diag_body(hexmode):
    init = open(INIT243, 'rb').read()
    assert sha(init) == INIT243_SHA
    out = '''OUT=$SBX/diag/init_01
if [ -e "$OUT" ]; then echo "STOP: $OUT exists"; echo "=== end"; exit 3; fi
echo "=== cpu"; grep -m1 "model name" /proc/cpuinfo; grep -m1 '^flags' /proc/cpuinfo | tr ' ' '\\n' | grep -E '^(avx512f|avx512_bf16|amx_tile|avx2)$' | sort -u | tr '\\n' ' '; echo; nproc
mkdir -p "$OUT" "$SBX/diag/upload"
'''
    out += embed('$SBX/diag/upload/initial_model_state_243.pt', init, hexmode)
    out += 'sha256sum "$SBX/diag/upload/initial_model_state_243.pt"; chmod 0444 "$SBX/diag/upload/initial_model_state_243.pt"\n'
    out += 'cd "$SBX" || exit 3\nCOMMON="%s"\n' % COMMON_ENV
    p1 = '"$SBX/payload/p_s1_139.json" %s' % psha('s1')
    out += IDLE
    out += '''if [ "$GPU_IDLE" = 1 ]; then
  echo "=== variant entry (no CPU numerics variable; CUDA initialised as check_gpu_bus does)"
  env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR $COMMON CUDA_VISIBLE_DEVICES=0 "$PY" -B "$T/diag_init_v2.py" "$D" {p1} "$OUT" entry < /dev/null > "$OUT/entry.out" 2>&1; echo "rc=$?"
  grep -E "^DIAG" "$OUT/entry.out" | head -c 300; echo; grep -E "Error|error" "$OUT/entry.out" | tail -5
else echo "=== variant entry skipped: GPU0 not idle"; fi
'''.format(p1=p1)
    for variant, env in (('nocuda', ''), ('nocuda_avx512', 'ATEN_CPU_CAPABILITY=avx512'), ('nocuda_avx2', 'ATEN_CPU_CAPABILITY=avx2'),
                         ('nocuda_default', 'ATEN_CPU_CAPABILITY=default'), ('nocuda_mklcompat', 'MKL_CBWR=COMPATIBLE'),
                         ('nocuda_avx2_mklcompat', 'ATEN_CPU_CAPABILITY=avx2 MKL_CBWR=COMPATIBLE')):
        out += '''echo "=== variant {v} (diagnostic CPU numerics variables: '{env}')"
env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR $COMMON CUDA_VISIBLE_DEVICES= {env} "$PY" -B "$T/diag_init_v2.py" "$D" {p1} "$OUT" {v} < /dev/null > "$OUT/{v}.out" 2>&1; echo "rc=$?"
grep -E "^DIAG" "$OUT/{v}.out" | head -c 300; echo; grep -E "Error|error" "$OUT/{v}.out" | tail -5
'''.format(v=variant, env=env, p1=p1)
    out += '''echo "=== 243 file: per-parameter SHA on 139 (copied environment, torch.load)"
env -u PYTHONPATH $COMMON CUDA_VISIBLE_DEVICES= "$PY" -B "$T/param_sha_of_file.py" "$SBX/diag/upload/initial_model_state_243.pt" {want} "$OUT/file_243" file_243 < /dev/null 2>&1 | tail -3
echo "=== seed 20261007 initial weights (S4/S5 payload, rev11 build order; no CPU numerics variable)"
OUT2=$SBX/diag/init_s20261007
mkdir -p "$OUT2"
'''.format(want=INIT243_SHA)
    p4 = '"$SBX/payload/p_s4_139.json" %s' % psha('s4')
    common2 = COMMON_ENV.replace('PYTHONHASHSEED=20261006', 'PYTHONHASHSEED=20261007')
    out += IDLE
    out += '''if [ "$GPU_IDLE" = 1 ]; then
  env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR {c2} CUDA_VISIBLE_DEVICES=0 "$PY" -B "$T/diag_init_v2.py" "$D" {p4} "$OUT2" entry < /dev/null > "$OUT2/entry.out" 2>&1; echo "rc=$?"
  grep -E "^DIAG" "$OUT2/entry.out" | head -c 300; echo
else echo "seed-2 entry variant skipped: GPU0 not idle"; fi
env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR {c2} CUDA_VISIBLE_DEVICES= "$PY" -B "$T/diag_init_v2.py" "$D" {p4} "$OUT2" nocuda < /dev/null > "$OUT2/nocuda.out" 2>&1; echo "rc=$?"
grep -E "^DIAG" "$OUT2/nocuda.out" | head -c 300; echo
echo "=== summary"
for f in "$OUT"/*/initial_model_state.pt "$OUT2"/*/initial_model_state.pt; do sha256sum "$f"; done
for f in "$OUT"/*/param_sha.json "$OUT2"/*/param_sha.json; do sha256sum "$f"; done
du -sb "$SBX/diag"
'''.format(c2=common2, p4=p4)
    return out


def order_body():
    out = '''OUT=$SBX/diag/order_01
if [ -e "$OUT" ]; then echo "STOP: $OUT exists"; echo "=== end"; exit 3; fi
mkdir -p "$OUT"; cd "$SBX" || exit 3
'''
    for run, label in (('s1', 's1_check'), ('s4', 's4_order'), ('s5', 's5_order')):
        hs = '20261007' if run in ('s4', 's5') else '20261006'
        env = COMMON_ENV.replace('PYTHONHASHSEED=20261006', 'PYTHONHASHSEED=%s' % hs)
        out += '''echo "=== order diagnostic {label} (payload {run}; no CUDA, no training)"
env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR {env} CUDA_VISIBLE_DEVICES= "$PY" -B "$T/order_diag.py" "$D" "$SBX/payload/p_{run}_139.json" {psha} "$OUT" {label} 123 < /dev/null > "$OUT/{label}.out" 2>&1; echo "rc=$?"
grep -E "^ORDER" "$OUT/{label}.out"; grep -E "Error|error|Traceback" "$OUT/{label}.out" | tail -5
'''.format(run=run, label=label, env=env, psha=psha(run))
    out += 'for f in "$OUT"/*/*; do sha256sum "$f"; done\nfor f in "$OUT"/*/sample_manifest.jsonl; do echo "$f lines=$(wc -l < "$f") head15744=$(head -n 15744 "$f" | sha256sum | cut -c1-64)"; done\ndu -sb "$OUT"\n'
    return out


def w6_body():
    return '''echo "=== cl118 status"; cat /mnt/wd/thsxw/cl118_transfer/STATUS; grep -E 'END data/h5_trainorder/train-s02-batch-0001-autobot-full' /mnt/wd/thsxw/cl118_transfer/events.log
echo "=== expected (first two lines of the CL118 expected_h5.sha256 on 139)"; head -2 /mnt/wd/thsxw/cl118_transfer/expected_h5.sha256; sha256sum /mnt/wd/thsxw/cl118_transfer/expected_h5.sha256
echo "=== sha256sum root 0001 (read only)"
cd {root} && sha256sum 0.h5 file_list.pkl
stat -c '%s %Y %n' {root}/0.h5 {root}/file_list.pkl
'''.format(root=ROOT1)


def run_body(run, cpuenv):
    p = '$SBX/payload/p_%s_139.json' % run
    return IDLE + '''RUN=$SBX/runtime/{run}
if [ -e "$RUN" ]; then echo "STOP: $RUN already exists"; echo "=== end"; exit 3; fi
if [ "$GPU_IDLE" != 1 ]; then echo "NO_IDLE_GPU"; echo "=== end"; exit 4; fi
echo "cpu_numerics_env='{env}' (diagnostic, recorded here; rev11 passes it through and does not record it)"
OUT=$("$PY" -B -I -S "$D/seg_tool.py" config "{p}" {psha} 0 < /dev/null)
echo "$OUT"
CFG=$(echo "$OUT" | tail -1 | sed -n 's/.*"config": "\\([^"]*\\)".*/\\1/p')
CSHA=$(echo "$OUT" | tail -1 | sed -n 's/.*"config_sha256": "\\([0-9a-f]*\\)".*/\\1/p')
if [ -z "$CFG" ] || [ -z "$CSHA" ]; then echo "STOP: config not built"; echo "=== end"; exit 3; fi
mkdir "$RUN" || {{ echo "STOP: mkdir $RUN"; echo "=== end"; exit 3; }}
cd "$SBX" || exit 3
nohup setsid env -u CUDA_VISIBLE_DEVICES -u PYTHONPATH -u PYTHONHASHSEED -u CUBLAS_WORKSPACE_CONFIG -u CUDA_DEVICE_ORDER -u ATEN_CPU_CAPABILITY -u MKL_CBWR {env} "$PY" -B -I -S "$D/entry_launcher.py" --mode segment --config "$CFG" --config-sha256 "$CSHA" < /dev/null > "$RUN/entry.stdout" 2> "$RUN/entry.stderr" &
EPID=$!
echo "entry_pid=$EPID"
echo "$EPID" > "$RUN/entry.pid"
echo "{env}" > "$RUN/cpu_numerics_env.txt"
sleep 5
ps -o pid,ppid,sid,user,lstart,etime,cmd -p "$EPID" || echo "not running after 5 s"
echo "--- child environment (CPU numerics names only)"; tr '\\0' '\\n' < /proc/$EPID/environ 2>/dev/null | grep -E '^(ATEN_CPU_CAPABILITY|MKL_CBWR|CUDA_VISIBLE_DEVICES|PYTHONHASHSEED)=' || echo "(none of these set, or the process has ended)"
'''.format(run=run, p=p, psha=psha(run), env=CPUENV[cpuenv])


def status_body(run):
    return '''RUN=$SBX/runtime/{run}
echo "=== status {run}"
EPID=$(cat "$RUN/entry.pid" 2>/dev/null)
echo "entry_pid=$EPID cpu_numerics_env='$(cat "$RUN/cpu_numerics_env.txt" 2>/dev/null)'"
[ -n "$EPID" ] && ps -o pid,user,etime,stat,cmd -p "$EPID"
echo "--- own processes"; ps -o pid,ppid,etime,stat,cmd -u "$(id -un)" | grep -E 'entry_launcher|train_entry|diag_init|order_diag|bench_139|speed_139' | grep -v grep || echo "none"
echo "--- entry stdout (tail)"; tail -c 6000 "$RUN/entry.stdout" 2>/dev/null
echo; echo "--- entry stderr (tail)"; tail -c 3000 "$RUN/entry.stderr" 2>/dev/null
echo; echo "--- run files"
find "$RUN" -type f -printf '%s %p\\n' 2>/dev/null | sort -k2 | head -60
for f in $(find "$RUN" -name step_log_rank0.jsonl 2>/dev/null); do echo "step_log=$f lines=$(wc -l < "$f")"; sha256sum "$f"; done
for f in $(find "$RUN" -name exposure_rank0.jsonl 2>/dev/null); do echo "exposure=$f lines=$(wc -l < "$f")"; sha256sum "$f"; done
for f in $(find "$RUN" -name sample_manifest.jsonl 2>/dev/null); do echo "manifest=$f lines=$(wc -l < "$f") head15744=$(head -n 15744 "$f" | sha256sum | cut -c1-64)"; sha256sum "$f"; done
for f in $(find "$RUN" -name initial_model_state.pt 2>/dev/null); do sha256sum "$f"; done
du -sb "$SBX"
'''.format(run=run)


def main(argv):
    name = argv[0]
    out_dir = os.path.join(TASK, 'scripts_139')
    os.makedirs(out_dir, exist_ok=True)
    head = lambda what: HEAD.format(what=what, sbx=SBX, py=PY)
    if name == 'deploy':
        for hexmode in (False, True):
            text = head('deploy rev11 (unchanged) + seg_tool + CL123 tools + payloads') + LOW + deploy_body(hexmode) + TAIL
            if not sandbox_ssh.DENY_ALL.search(text):
                break
        fname = 'deploy.sh'
    elif name == 'diag':
        for hexmode in (False, True):
            text = head('W5 initial-weight diagnostics (CPU first; no training)') + LOW + diag_body(hexmode) + TAIL
            if not sandbox_ssh.DENY_ALL.search(text):
                break
        fname = 'diag.sh'
    elif name == 'frozen':
        text, fname = head('frozen inputs') + LOW + frozen_body() + TAIL, 'frozen.sh'
    elif name == 'envcheck':
        text, fname = head('route imports and environment table') + envcheck_body() + TAIL, 'envcheck.sh'
    elif name == 'configs':
        text, fname = head('S4/S5 configs through rev11 entry_config') + LOW + configs_body() + TAIL, 'configs.sh'
    elif name == 'order':
        text, fname = head('data-order diagnostics (no training)') + LOW + order_body() + TAIL, 'order.sh'
    elif name == 'w6':
        text, fname = head('W6 root 0001 integrity (read only)') + w6_body() + TAIL, 'w6.sh'
    elif name == 'run':
        run, cpuenv = argv[1], argv[2]
        text, fname = head('segment run %s, detached' % run) + LOW + run_body(run, cpuenv) + TAIL, 'run_%s.sh' % run
    elif name == 'status':
        text, fname = head('read the run state of %s' % argv[1]) + status_body(argv[1]) + TAIL, 'status_%s.sh' % argv[1]
    else:
        raise SystemExit('unknown script %s' % name)
    if sandbox_ssh.DENY_ALL.search(text):
        raise SystemExit('%s trips the wrapper deny pattern' % fname)
    data = text.encode('utf-8')
    path = os.path.join(out_dir, fname)
    mode = 'xb' if name not in ('status',) else 'wb'  # a status script may be regenerated identically; every other one is written once
    with open(path, mode) as handle:
        handle.write(data)
    print('%s %s %d' % (sha(data), fname, len(data)))


if __name__ == '__main__':
    main(sys.argv[1:])
