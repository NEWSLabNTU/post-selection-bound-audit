"""CL526 section 2.1-2.2: unwrap the three formal configs for diag_init.py and build the two plain-shell run scripts.

Structure only, no value changed; printed key by key.  Expected, written before the run:
  - the job's own run_config (job_formal_local.py a85d4d20) gives back, byte for byte, the configs deployed for seed 2 and M_X v2;
    so M_Y's config, not yet written by any job, is the one that same rule gives from M_Y's pinned payload and job.json;
  - every unwrapped value equals its wrapped value, with the same key set;
  - for seed 2 and M_X v2, every key diag_init.py reads equals what that training's run record says the entry used.
Environment: CL117's nocuda run (sandbox_log #21): PYTHONHASHSEED (the run's own), CUBLAS_WORKSPACE_CONFIG, CUDA_DEVICE_ORDER and
PYTHONPATH from the run's bound environment, CUDA_VISIBLE_DEVICES empty; nothing added.  The two CPU dispatch variables stay unset.

usage: python -I -B build_rebuild.py NEW_OUT_DIR"""
import base64, hashlib, importlib.util, json, os, shlex, sys

out = sys.argv[1]
T5 = 'D:/Codex/2026-10-23/task-5/'
C = T5 + 'cl417_exposure_retraining/'
MY = C + 'launch/out_r2/241/00000000_04_00.0/cl417-my-s20261007-v1/'
JOB_PY = C + 'launch/job_formal_local.py'
OUT241 = '/home/thsxw/cl417_exposure/rebuild_cl526_01'
DIAG241 = '/mnt/evo/thsxw/cl117_dev/diag/init_01/diag_init.py'
DIAG_SHA = '76178c94bd47d60ef4dd0a0ed381128a0b7295c3243a15ab56b9fcd0321fe930'
SRC241 = '/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007'
MXRUN = '/home/thsxw/cl417_exposure/mx_r2/runtime/cl417-mx-s20261007-v2/runs/419f3d89d8a64662975b40c5c7da31c9'
ENTRY_FILES = ['entry_budget.py', 'entry_checkpoint.py', 'entry_config.py', 'entry_determinism.py', 'entry_env.py', 'entry_launcher.py', 'entry_ledger.py',
               'entry_lr_adapter.py', 'entry_samples.py', 'entry_stop.py', 'entry_verification.py', 'lineage_check.py', 'train_entry.py']
DIAG_READS = ('unitraj_root', 'bound_source_sha256', 'multistep_lr_adapter', 'float32_matmul_precision', 'seed', 'budget_save_hard_limit_bytes',
              'upstream_config_yaml', 'method_yaml', 'lr_scale_with_batch', 'learning_rate', 'exp_name', 'debug', 'devices', 'load_num_workers',
              'cache_path', 'train_roots', 'use_cache', 'train_batch_size')
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
canon = lambda x: json.dumps(x, sort_keys=True, ensure_ascii=False)
problems = []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rd(path, want):
    with open(path, 'rb') as f:
        data = f.read()
    if sha(data) != want:
        sys.exit('STOP: %s is %s' % (path, sha(data)))
    print('input %s %s' % (path.replace(T5, ''), want))
    return data


def write(rel, data):
    path = os.path.join(out, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data)
    return path


man = {}
for ln in rd(T5 + 'cl117_port_entry/DELIVERY_MANIFEST_CL117.sha256', 'aa431b9fb3e9ef9fb5d74d17d84798c40cc6aa3400bacce162802656798d7464').decode('utf-8').splitlines():
    if ln.strip():
        h, n = ln.split(None, 1)
        man[n.lstrip('*').strip()] = h
if man.get('sandbox/diag_init.py') != DIAG_SHA:
    sys.exit('STOP: diag_init.py is not the delivered one')
rd(T5 + 'cl117_port_entry/sandbox/diag_init.py', DIAG_SHA)
rd(JOB_PY, 'a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533')
blobs = {}
for ln in rd(C + 'checks/20261122_supp09_s3/records/v31/collected.txt', '3a0fcd8210b4231d8f6aced157558d8509c267dd6606b3c69bf46e89195a7fc8').decode('utf-8', 'replace').splitlines():
    if ln.startswith('BLOB|'):
        tag, digest, body = ln.split('|')[1:]
        blobs[tag] = base64.b64decode(body)
        if sha(blobs[tag]) != digest:
            sys.exit('STOP: damaged blob ' + tag)

os.makedirs(out)
RUNS = {'seed2': {'payload': blobs['s2.payload'], 'job': blobs['s2.job'], 'deployed': blobs['s2.config'], 'record': blobs['s2.run_record']},
        'mx_v2': {'payload': blobs['v2.payload'], 'job': blobs['v2.job'], 'deployed': blobs['v2.config'], 'record': blobs['v2.run_record']},
        'my': {'payload': rd(MY + 'job_payload.json', 'b409de775348d752051ba3f8bc75b8a7191909f7b46d7a53561851e398a6f4e7'),
               'job': rd(MY + 'job.json', 'b773545972f7f7b24ff064731161eaa43b7203ab6854433c2a48c414ef552dec')}}
built = {'out241': OUT241, 'runs': {}}
envs = {}
for tag, r in RUNS.items():
    p, j = write('src/%s.job_payload.json' % tag, r['payload']), write('src/%s.job.json' % tag, r['job'])
    keep = sys.argv
    sys.argv = [JOB_PY, p, sha(r['payload']), j, sha(r['job'])]
    spec = importlib.util.spec_from_file_location('job_' + tag, JOB_PY)
    job = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(job)  # definitions and the two bound reads; main() is not called
    sys.argv = keep
    run = job.PAYLOAD['runs'][0]
    wrapped = job.config_bytes(job.run_config(run, {'frozen_sha': job.JOB['frozen_sha']}))
    if 'deployed' in r:
        same = wrapped == r['deployed']
        print('CONFIG %s rule_output=%s deployed=%s %s' % (tag, sha(wrapped), sha(r['deployed']), 'EQUAL' if same else 'DIFFERENT'))
        if not same:
            problems.append(tag + ': run_config does not give back the deployed config')
    else:
        print('CONFIG %s rule_output=%s (no job has written it yet)' % (tag, sha(wrapped)))
    write('wrapped/%s.json' % tag, wrapped)
    fields = json.loads(wrapped.decode('utf-8'))['fields']
    if not all(isinstance(v, dict) and 'value' in v for v in fields.values()):
        sys.exit('STOP: a field without a value in ' + tag)
    line = json.dumps({'fields': {k: v['value'] for k, v in fields.items()}}, ensure_ascii=True, separators=(',', ':'))
    back = json.loads(line)['fields']
    for k in sorted(set(fields) | set(back)):
        same = k in fields and k in back and canon(fields[k]['value']) == canon(back[k])
        print('KEY %-6s %-48s %s' % (tag, k, 'EQUAL' if same else 'DIFFERENT'))
        if not same:
            problems.append('%s: key %s changed' % (tag, k))
    print('KEYS %s before=%d after=%d' % (tag, len(fields), len(back)))
    if 'record' in r:
        used = json.loads(r['record'].decode('utf-8'))['values']
        bad = [k for k in DIAG_READS if canon(back.get(k)) != canon(used.get(k))]
        print('DIAG_READS %s compared=%d to the run record, different=%s' % (tag, len(DIAG_READS), bad or 'none'))
        problems += ['%s: %s differs from the run record' % (tag, k) for k in bad]
    data = (line + '\n').encode('ascii')
    write('inputs/%s.json' % tag, data)
    built['runs'][tag] = {'config_sha256': sha(wrapped), 'input_sha256': sha(data), 'input_line': line}
    envs[tag] = {k: run['env'][k] for k in sorted(run['env']) if k != 'CUDA_VISIBLE_DEVICES'}
    if sorted(envs[tag]) != ['CUBLAS_WORKSPACE_CONFIG', 'CUDA_DEVICE_ORDER', 'PYTHONHASHSEED', 'PYTHONPATH']:
        problems.append('%s: bound environment keys %s' % (tag, sorted(run['env'])))
    built['runs'][tag]['env'] = dict(envs[tag], CUDA_VISIBLE_DEVICES='')
    built['interpreter'] = job.PAYLOAD['interpreter']
if len({canon(e) for e in envs.values()}) != 1:
    problems.append('the bound environments differ between the three runs')
seeded = [e for e in (json.loads(x) for x in blobs['v2.events'].decode('utf-8').splitlines()) if e.get('kind') == 'seeded']
if len(seeded) != 1:
    sys.exit('STOP: seeded events')
built['mx_v2_seeded'] = seeded[0]
built['diag_sha256'] = DIAG_SHA
if problems:
    for p in problems:
        print('PROBLEM', p)
    print('BUILD FAILED problems=%d; no run script written' % len(problems))
    sys.exit(10)

COMMON = ' '.join(shlex.quote('%s=%s' % kv) for kv in sorted(envs['seed2'].items()))
WANT = ['%s  src/%s' % (man['rev11/src/' + n], n) for n in ENTRY_FILES] + ['%s  bin/diag_init.py' % DIAG_SHA]

HEAD = '''# CL526 section 2: rebuild initial weights with diag_init.py, nocuda, CPU. Part @PART@. Plain shell; no inline program.
# Writes only under @OUT@ (new). No data set, no forward pass, no signal. M_X is only read.
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,utilization.gpu --format=csv,noheader || { echo "RESULT_ERROR nvidia-smi"; exit 20; }
set -u
set -C
export LC_ALL=C
OUT=@OUT@
PY=@PY@
JOB=3011940
ENTRY=3012027
MXRUN=@MXRUN@
err() { echo "RESULT_ERROR $*"; exit 20; }
gpu() {
  echo "GPU_BEGIN|$1|$(date -Iseconds)"
  nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader || err "nvidia-smi $1"
  nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader || err "nvidia-smi apps $1"
  for p in $JOB $ENTRY; do echo "MX|$1|$p|$(stat -c %U /proc/$p 2>/dev/null)|$(sed 's/^.*) //' /proc/$p/stat 2>/dev/null | cut -d' ' -f20)"; done
  echo "MX_STEPS|$1|$(wc -l < $MXRUN/step_log_rank0.jsonl)"
  echo "GPU_END|$1"
}
WANT=@WANT@
bytes() { ( cd "$OUT" && printf '%s\\n' "$WANT" | sha256sum -c --quiet - ) || err "program bytes $1"; echo "BYTES|$1|ok|$(sha256sum < "$OUT/bin/diag_init.py" | cut -c1-64)"; }
run_one() {
  tag=$1
  want=$2
  input=$OUT/inputs/$tag.json
  [ "$(sha256sum < "$input" | cut -c1-64)" = "$want" ] || err "input $tag"
  echo "INPUT|$tag|$want"
  bytes "before_$tag"
  gpu "before_$tag"
  CHILD=(env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR @COMMON@ CUDA_VISIBLE_DEVICES=)
  for k in ATEN_CPU_CAPABILITY MKL_CBWR; do
    if "${CHILD[@]}" env | grep -q "^$k="; then err "$k is set in the child"; else echo "CHILD_UNSET|$tag|$k"; fi
  done
  "${CHILD[@]}" env | grep -E '^(CUDA_VISIBLE_DEVICES|CUDA_DEVICE_ORDER|CUBLAS_WORKSPACE_CONFIG|PYTHONHASHSEED|PYTHONPATH|OMP_NUM_THREADS|MKL_NUM_THREADS|LC_ALL)=' | sed "s#^#CHILD_ENV|$tag|#"
  cd "$OUT" || err "cd"
  "${CHILD[@]}" nice -n 19 "$PY" -B "$OUT/bin/diag_init.py" "$OUT/src" "$input" "$want" "$OUT/runs/$tag" nocuda < /dev/null > "$OUT/logs/$tag.out" 2> "$OUT/logs/$tag.err"
  rc=$?
  echo "RUN_RC|$tag|$rc"
  sed -n "s#^DIAG #DIAG|$tag|#p" "$OUT/logs/$tag.out"
  tail -c 1500 "$OUT/logs/$tag.err" | sed "s#^#STDERR|$tag|#"
  bytes "after_$tag"
  gpu "after_$tag"
  [ "$rc" -eq 0 ] || err "diag_init $tag rc $rc"
  echo "STATE_FILE|$tag|$(sha256sum < "$OUT/runs/$tag/nocuda/initial_model_state.pt" | cut -c1-64)"
  echo "PARAM_FILE|$tag|$(sha256sum < "$OUT/runs/$tag/nocuda/param_sha.json" | cut -c1-64)"
}
echo "PART_START|@PART@|$(hostname)|$(date -Iseconds)"
echo "MX_SEEDED|$(grep '"seeded"' $MXRUN/run_events.jsonl)"
'''
SETUP = '''echo "INTERP|$(readlink -f $PY)"
echo "CPU|$(grep -m1 'model name' /proc/cpuinfo)|nproc=$(nproc)"
[ ! -e "$OUT" ] || err "OUT exists"
avail=$(df -B1 --output=avail /home/thsxw | tail -n 1 | tr -d ' ')
echo "SPACE|/home/thsxw|$avail"
[ "$avail" -ge 150000000000 ] || err "space"
mkdir "$OUT" "$OUT/bin" "$OUT/src" "$OUT/inputs" "$OUT/runs" "$OUT/logs" || err "mkdir"
cp @DIAG@ "$OUT/bin/diag_init.py" || err "copy diag"
for f in @FILES@; do cp "@SRC@/$f" "$OUT/src/$f" || err "copy $f"; done
@INPUTS@
'''
TAIL = 'echo "PART_END|@PART@|$(date -Iseconds)"\n'


def script(part, setup, tags):
    s = HEAD
    if setup:
        puts = '\n'.join("printf '%%s\\n' %s > \"$OUT/inputs/%s.json\" || err \"write %s\"" % (shlex.quote(built['runs'][t]['input_line']), t, t) for t in RUNS)
        s += SETUP.replace('@DIAG@', DIAG241).replace('@FILES@', ' '.join(ENTRY_FILES)).replace('@SRC@', SRC241).replace('@INPUTS@', puts)
    s += ''.join('run_one %s %s\n' % (t, built['runs'][t]['input_sha256']) for t in tags) + TAIL
    for k, v in (('@PART@', part), ('@OUT@', OUT241), ('@PY@', built['interpreter']), ('@MXRUN@', MXRUN), ('@WANT@', shlex.quote('\n'.join(WANT))), ('@COMMON@', COMMON)):
        s = s.replace(k, v)
    data = s.encode('utf-8')
    write('remote_%s.sh' % part, data)
    built['script_%s' % part] = sha(data)
    print('SCRIPT %s %s bytes=%d' % (part, sha(data), len(data)))


script('A', True, ['seed2'])
script('B', False, ['mx_v2', 'my'])
for t in built['runs'].values():
    del t['input_line']
write('BUILT.json', (json.dumps(built, indent=1, sort_keys=True) + '\n').encode('utf-8'))
print('BUILD OK problems=0')
