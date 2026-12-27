"""Writes the check and production files of one MTR nuPlan seed on 118 GPU1 from the files used for seed 06.  Starts nothing.
usage: python -B make_set.py CONFIG.json OUT_DIR        (OUT_DIR new)
Every changed file is made from its 06 original (bound by digest) by replacements that must each match exactly once; DIFF_<file>.txt holds the
difference.  CONFIG.json names the seed, the ledger program, the job files with their digests and the memory increments in MiB.
r2 of make_set.py: a seed whose files are not on the server yet lists them under "carry"; without "release_doc" no production start is written."""
import difflib
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
S06 = T5 / 'cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212'
sha = lambda b: hashlib.sha256(b).hexdigest()
ORIGINAL = {'tools/chain_checks.sh': 'a49d9e9be921b27ee74ae587170fea6821b43d59451a52676a03302c2c240adc',
            'tools/chain_prod.sh': '92e586371b317c4368acac9fcdf7dc7be3305b91971b117e55e3adbb1c2444ee',
            'tools/diag_float64_r3.py': '8708d533e96067e028e30fe2c176446ac9878d09c3d0078254dbfb9b132461f9',
            'tools/diag_map_selection_r2.py': 'd6fc56b9b739b155071afef90df80fbfad6c2cd8949a71fc78f0a5f92b7ec537',
            'tools/gap_profile.py': '80835da4dfa41524223ed8a4035eb6162f3d6fec23d8a5313792adfcc6b54ad2',
            'tools/compare_ledgers.py': '8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d',
            'tools/judge_float64_r2.py': '85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f'}
P = '/home/thsxw/mtr_eval_118_20261212/prod_r1'
E = '/home/thsxw/mtr_eval_118_20261212'
O = '/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212'
L = '/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212'
PY = '/home/thsxw/cl820/cl823/venv/bin/python'
CARD = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'


def original(name):
    b = (S06 / name).read_bytes()
    if sha(b) != ORIGINAL[name]:
        sys.exit('REFUSED: original ' + name)
    return b.decode('utf-8')


def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'xb') as f:
        f.write(text.encode('utf-8'))


def edit(name, out, pairs, target):
    old = new = original(name)
    for a, b in pairs:
        if new.count(a) != 1:
            sys.exit('REFUSED: %s has %d of %r' % (name, new.count(a), a[:80]))
        new = new.replace(a, b)
    put(target / out, new)
    put(target / ('DIFF_%s.txt' % Path(out).name), ''.join(difflib.unified_diff(old.splitlines(True), new.splitlines(True), name, out, n=0)))
    return new


def carry(files):
    """Shell lines that write files below $P with their digests checked; an existing file stops the script."""
    out = []
    for i, (rel, b) in enumerate(sorted(files.items())):
        tag = 'EOF_%d' % i
        if ('\n' + tag + '\n').encode() in b or not b.endswith(b'\n') or b'\r' in b:
            sys.exit('REFUSED: file content ' + rel)
        out += ['test ! -e $P/%s' % rel, "cat > $P/%s <<'%s'" % (rel, tag), b.decode('utf-8')[:-1], tag, "echo '%s  %s' | sha256sum -c --quiet" % (sha(b), rel)]
    return out


def main(cfg_path, out):
    c = json.loads(Path(cfg_path).read_text(encoding='utf-8'))
    tag, seed, prog, out = c['tag'], str(c['seed']), c['ledger_program'], Path(out)
    out.mkdir(parents=True)
    checks, prod, diag = 'checks_gpu1_%s_w2' % tag, 'prod_%s_gpu1' % tag, 'diag_64_%s_w2' % tag
    jobs = {}
    for k, j in c['jobs'].items():
        raw = (T5 / j['path']).read_bytes()
        d = json.loads(raw)
        if sha(raw) != j['sha256'] or d['name'] != k or d['seed'] != c['seed'] or d['gpu_uuid'] != CARD:
            sys.exit('REFUSED: job ' + k)
        jobs[k] = dict(j, raw=raw, core=sha(json.dumps({a: b for a, b in d.items() if a != 'release'}, sort_keys=True, separators=(',', ':')).encode()))
    new_checks = [k for k, j in jobs.items() if j['set'] == 'checks_new']
    old_checks = [k for k, j in jobs.items() if j['set'] == 'checks_done']
    prods = [k for k, j in jobs.items() if j['set'] == 'prod']
    name = lambda x: 'gpu1_%s_%s' % (x, tag)
    seedline = ('PYTHONHASHSEED=20261006', 'PYTHONHASHSEED=' + seed)

    # checks: the 06 chain with the new set, the seed, the program and the wait for memory
    edit('tools/chain_checks.sh', 'tools/chain_checks_%s.sh' % tag, [
        (' checks_gpu1) CARD=', ' %s) CARD=' % checks), seedline, ('while read -r JOB SHA; do', 'while read -r JOB SHA MIB; do'),
        ('for TRY in 1 2 3 4 5 6; do', 'for TRY in $(seq 1 1440); do      # one reading a minute, at most a day'),
        ('echo "$(date -Is) start $JOB try $TRY"', 'if [ $TRY -eq 1 ] || [ $((TRY % 30)) -eq 0 ]; then echo "$(date -Is) start $JOB try $TRY"; fi'),
        ('tools/ledger_4090_r2.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA"', 'tools/%s supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" --gpu-increment-mib "$MIB"' % prog),
        ('    sleep 10\n', '    sleep 60\n')], out)
    order = ''.join('%s %s %d\n' % (k, jobs[k]['sha256'], jobs[k]['mib']) for k in new_checks)
    put(out / 'jobs' / checks / 'ORDER.txt', order)
    pairs = [('K6b', 'cert_off', 40), ('K5', 'formal_perm', 10), ('K6a', 'formal_batch64', 10)]
    k7 = 'K7 originals %s -\n' % name('originals') if name('originals') in new_checks else ''
    put(out / 'jobs' / checks / 'PAIRS.txt', ''.join('%s pair %s %s\n' % (k, name('formal_off'), name(x)) for k, x, _ in pairs) + k7)

    # double precision for K5 and K6: the 06 programs on the program of this seed, with the signed increment
    lib = Path(prog).stem
    edit('tools/diag_map_selection_r2.py', 'tools/diag_map_selection_%s.py' % tag, [
        ('import ledger_4090_r2 as L', 'import %s as L' % lib), ('free, note = L.card_free(job)', 'free, note = L.card_free(job, %d)' % c['diag_mib'])], out)
    edit('tools/diag_float64_r3.py', 'tools/diag_float64_%s.py' % tag, [
        ('import ledger_4090_r2 as L', 'import %s as L' % lib), ('from diag_map_selection_r2 import Selections', 'from diag_map_selection_%s import Selections' % tag),
        ('free, note = L.card_free(job)', 'free, note = L.card_free(job, %d)' % c['diag_mib'])], out)
    where = lambda x: 'jobs/%s/%s.json' % (checks if name(x) in new_checks else c['old_checks_set'], name(x))
    run = ['# profile of each pair on the CPU; a pair with an action above 0.1 mm goes to the double-precision test and its five criteria.  Window names stay here.',
           'set -u', 'E=%s' % E, 'P=%s' % P, 'O=%s' % O, 'PY=%s' % PY, 'CARD=%s' % CARD, 'cd $P/%s || exit 2' % diag,
           'ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=%s PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"' % seed,
           'one() {     # NAME SECOND_LEDGER SECOND_JOB SECOND_SHA FIXED', '  test -f $P/log/%s/cmp/$1.rc && [ "$(cat $P/log/%s/cmp/$1.rc)" = 0 ] || { echo "$1 NOT_COMPARED"; return 1; }' % (checks, checks),
           '  env $ENVV CUDA_VISIBLE_DEVICES= nice -n 10 $PY -B gap_profile.py $O/%s $O/$2 PROFILE_$1.json $1 > PROFILE_$1.out 2> PROFILE_$1.err || { echo "$1 PROFILE_FAILED"; return 1; }' % name('formal_off'),
           '  N=$($PY -B count_over.py PROFILE_$1.json) || return 1', '  echo "$(date -Is) $1 above_0.1mm $N"', '  [ "$N" -gt 0 ] || { echo "$1 NOTHING_OVER"; return 0; }',
           '  for TRY in $(seq 1 1440); do',
           '    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u diag_float64_%s.py $P/%s %s PROFILE_$1.json $(sha256sum PROFILE_$1.json | cut -d" " -f1) $P/$3 $4 DIAG64_$1.json $5 > DIAG_$1.$TRY.out 2> DIAG_$1.$TRY.err < /dev/null' % (tag, where('formal_off'), jobs[name('formal_off')]['sha256']),
           '    RC=$?', '    [ $RC -eq 4 ] || break', '    sleep 60', '  done', '  echo "$(date -Is) $1 DIAG_EXIT $RC try $TRY"', '  [ $RC -eq 0 ] || return 1',
           '  env $ENVV CUDA_VISIBLE_DEVICES= $PY -B judge_float64_r2.py DIAG64_$1.json --selftest > JUDGE_$1.out 2>&1', '  RC=$?', '  echo "$(date -Is) $1 JUDGE_EXIT $RC"', '  return $RC', '}', 'BAD=0']
    run += ['one %s %s %s %s %d || BAD=1' % (k, name(x), where(x), jobs[name(x)]['sha256'], n) for k, x, n in pairs]
    run += ['echo "$(date -Is) DIAG_ALL_END bad $BAD"']
    put(out / ('tools/run_diag_%s.sh' % tag), '\n'.join(run) + '\n')
    put(out / 'tools/count_over.py', '"""Prints the number of actions above 0.1 mm of a gap_profile.py record; refuses if its list has another length."""\nimport json\nimport sys\nd = json.load(open(sys.argv[1], encoding=\'utf-8\'))\nif d[\'above_0.1mm\'] != len(d[\'over\']):\n    sys.exit(\'REFUSED: list length\')\nprint(d[\'above_0.1mm\'])\n')

    # production: the 06 chain with the seed, the program and the wait for memory
    edit('tools/chain_prod.sh', 'tools/chain_prod_%s.sh' % tag, [
        seedline, ('PAUSE=120', 'PAUSE=60'), ('while read -r JOB SHA CORE; do', 'while read -r JOB SHA CORE MIB; do'), ('[ $WAITS -lt 720 ]', '[ $WAITS -lt 1440 ]'),
        ('tools/ledger_4090_r2.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA"', 'tools/%s supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" --gpu-increment-mib "$MIB"' % prog)], out)
    put(out / 'jobs' / prod / 'ORDER.txt', ''.join('%s %s %s %d\n' % (k, jobs[k]['sha256'], jobs[k]['core'], jobs[k]['mib']) for k in prods))
    rb = ['# full read-back of each production ledger once its exit code 0 is there; CPU only', 'P=%s' % P, 'cd $P/chain_r3/tools || exit 2']
    for k in prods:
        rb += ['for i in $(seq 1 5760); do [ -f $P/log/%s/%s.rc ] && break; sleep 60; done' % (prod, k), 'if [ "$(cat $P/log/%s/%s.rc 2>/dev/null)" = 0 ]; then' % (prod, k),
               '  nice -n 10 %s -B readback_ledger.py %s/%s %s /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl %s 2915 2563170 $P/log/%s/READBACK_%s.json > $P/log/%s/READBACK_%s.out 2>&1' % (PY, L, k, jobs[k]['sha256'], c['windows_sha256'], prod, k, prod, k),
               '  echo "$(date -Is) %s READBACK_EXIT $?"' % k, 'else', '  echo "$(date -Is) %s NOT_READ_BACK"' % k, 'fi']
    put(out / ('tools/readback_%s.sh' % tag), '\n'.join(rb) + '\n')

    program = (T5 / c['ledger_program_path']).read_bytes()
    if sha(program) != c['ledger_program_sha256']:
        sys.exit('REFUSED: ledger program')
    head = ['nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader', 'set -eu', 'umask 077', 'P=%s' % P, 'CARD=%s' % CARD, 'date -Is',
            '[ "$(hostname)" = newslab-118-server ]', 'cd $P', 'sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK', "echo '%s  tools/%s' | sha256sum -c --quiet" % (c['ledger_program_sha256'], prog),
            'df -BG --output=avail /home/thsxw/labdrive_home $P | tail -2']

    extra = {}
    for x in c.get('carry', []):
        extra[x['to']] = (T5 / x['path']).read_bytes()
        if sha(extra[x['to']]) != x['sha256']:
            sys.exit('REFUSED: ' + x['to'])
    first = [x for x in head if not (x.endswith('| sha256sum -c --quiet') and 'tools/' + prog in extra)] + ['test -f ' + x for x in c.get('must_exist', [])]

    # start of the checks
    files = dict(extra)
    files.update({'tools/chain_checks_%s.sh' % tag: (out / ('tools/chain_checks_%s.sh' % tag)).read_bytes()})
    for f in ('ORDER.txt', 'PAIRS.txt'):
        files['jobs/%s/%s' % (checks, f)] = (out / 'jobs' / checks / f).read_bytes()
    for k in new_checks:
        files['jobs/%s/%s.json' % (checks, k)] = jobs[k]['raw']
    for f, b in (('gap_profile.py', original('tools/gap_profile.py').encode()), ('compare_ledgers.py', original('tools/compare_ledgers.py').encode()), ('judge_float64_r2.py', original('tools/judge_float64_r2.py').encode()),
                 ('count_over.py', None), ('diag_map_selection_%s.py' % tag, None), ('diag_float64_%s.py' % tag, None), ('run_diag_%s.sh' % tag, None)):
        files['%s/%s' % (diag, f)] = b if b is not None else (out / 'tools' / f).read_bytes()
    s = first + ['test ! -e %s/%s' % (O, k) for k in new_checks] + ['test ! -e ctl/%s' % k for k in new_checks]
    s += ["echo '%s  jobs/%s/%s.json' | sha256sum -c --quiet" % (jobs[k]['sha256'], c['old_checks_set'], k) for k in old_checks]
    s += ['test -f %s/%s/LEDGER.jsonl' % (O, k) for k in old_checks if k in (name('cert_off'), name('formal_batch64'))]
    s += ['mkdir log/%s jobs/%s %s' % (checks, checks, diag)] + carry(files)
    s += ['echo FILES_OK %d' % len(files), "setsid nohup bash -c 'bash tools/chain_checks_%s.sh %s > log/%s/chain.log 2>&1 < /dev/null; bash %s/run_diag_%s.sh > %s/RUN.log 2>&1 < /dev/null' > /dev/null 2>&1 < /dev/null &" % (tag, checks, checks, diag, tag, diag),
          'echo "CHAIN_PID $!"', 'sleep 60', 'cat log/%s/chain.log' % checks, 'tail -n 3 log/%s/*.out | cut -c1-400' % checks, 'tail -c 600 log/%s/*.err' % checks, 'echo START_DONE', '']
    put(out / ('start/START_CHECKS_%s.sh' % tag.upper()), '\n'.join(s))

    # start of the production, from the release document
    if not c['release_doc']:
        print('NO_PRODUCTION_START no release document in the configuration')
        return sums(out)
    doc = (T5 / c['release_doc']).read_bytes()
    note = (T5 / c['release_receipt']).read_text(encoding='utf-8')
    if sha(doc) != c['release_doc_sha256'] or c['release_doc_sha256'] not in note or note.rstrip().splitlines()[-1] != 'RESULT: PASS':
        sys.exit('REFUSED: release document or its receipt')
    files = {'tools/chain_prod_%s.sh' % tag: (out / ('tools/chain_prod_%s.sh' % tag)).read_bytes(), 'tools/readback_%s.sh' % tag: (out / ('tools/readback_%s.sh' % tag)).read_bytes(),
             'jobs/%s/ORDER.txt' % prod: (out / 'jobs' / prod / 'ORDER.txt').read_bytes()}
    for k in prods:
        if jobs[k]['sha256'].encode() not in doc:
            sys.exit('REFUSED: the release does not name ' + k)
        files['jobs/%s/%s.json' % (prod, k)] = jobs[k]['raw']
        files['release/%s.json' % k] = (json.dumps(dict(schema='cl829-mtr-ledger-release-v1', seed=c['seed'], job_core_sha256=jobs[k]['core'], release_doc_sha256=c['release_doc_sha256']), sort_keys=True, indent=1) + '\n').encode()
    s = head + ['test ! -e %s/%s' % (L, k) for k in prods] + ['test ! -e ctl/%s' % k for k in prods]
    s += ["echo '537463c8ff3be7335ab372c1d7eeaa5240db986198b44240bfbbe30a2f753790  chain_r3/tools/readback_ledger.py' | sha256sum -c --quiet", 'mkdir -p release', 'mkdir log/%s jobs/%s' % (prod, prod)] + carry(files)
    s += ['echo FILES_OK %d' % len(files), 'setsid nohup bash tools/chain_prod_%s.sh %s $CARD > log/%s/chain.log 2>&1 < /dev/null &' % (tag, prod, prod), 'echo "CHAIN_PID $!"',
          'setsid nohup bash tools/readback_%s.sh > log/%s/readback.log 2>&1 < /dev/null &' % (tag, prod), 'echo "READBACK_PID $!"', 'sleep 100', 'cat log/%s/chain.log' % prod,
          'tail -n 4 log/%s/*.out | cut -c1-500' % prod, 'tail -c 600 log/%s/*.err' % prod, 'nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader', 'echo START_DONE', '']
    put(out / ('start/START_PROD_%s.sh' % tag.upper()), '\n'.join(s))
    sums(out)


def sums(out):
    text = ''.join('%s  %s\n' % (sha(p.read_bytes()), p.relative_to(out).as_posix()) for p in sorted(out.rglob('*')) if p.is_file())
    put(out / 'SUMS.txt', text)
    print(text, end='')


if __name__ == '__main__':
    main(*sys.argv[1:])
