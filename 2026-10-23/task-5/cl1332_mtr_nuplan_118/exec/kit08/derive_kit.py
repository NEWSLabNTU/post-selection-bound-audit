"""Makes make_seed_r4.py and make_set_r3.py of this folder from exec/kit (make_seed_r3.py, make_set_r2.py).  Every replaced text must occur exactly once; DIFF files beside them."""
import difflib
import hashlib
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
K = H.parent / 'kit'


def derive(src, want, dst, pairs):
    b = (K / src).read_bytes()
    if hashlib.sha256(b).hexdigest() != want:
        sys.exit('source digest %s %s' % (src, hashlib.sha256(b).hexdigest()))
    s = old = b.decode('utf-8')
    for x, y in pairs:
        if s.count(x) != 1:
            sys.exit('%s: %d times %r' % (src, s.count(x), x[:90]))
        s = s.replace(x, y)
    compile(s, dst, 'exec')
    for n, t in ((dst, s), ('DIFF_%s.txt' % dst, ''.join(difflib.unified_diff(old.splitlines(True), s.splitlines(True), src, dst, n=0)))):
        (H / n).write_bytes(t.encode('utf-8'))
        print(hashlib.sha256(t.encode('utf-8')).hexdigest(), n)


SEED = [
    ('usage: python -B make_seed_r3.py CHECKPOINT.json OUT_DIR(new)\n', 'usage: python -B make_seed_r4.py CHECKPOINT.json OUT_DIR(new)\n'
     'r4 of make_seed_r3.py: the ledger program can use a second card (two_card_ledger.py), two checks run on GPU0 (two-card control), the certificate job names GPU0 as its second card.\n'),
    ('Next: python -B make_set_r2.py OUT_DIR/config_sNN.json', 'Next: python -B make_set_r3.py OUT_DIR/config_sNN.json'),
    ("import sys\nfrom pathlib import Path\n\nX = Path", "import sys\nfrom pathlib import Path\n\nsys.path.insert(0, str(Path(__file__).resolve().parent))\nfrom two_card_ledger import two_cards  # noqa: E402\n\nX = Path"),
    ("sha = lambda b: hashlib.sha256(b).hexdigest()\n", "G1, G0 = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8', 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151'\nsha = lambda b: hashlib.sha256(b).hexdigest()\n"),
    ("        'prod_formal': (W2,", "        'gpu0_formal_off': (W2, '3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f', 'checks_gpu0', 13312, 2),\n"
     "        'gpu0_cert_off': (C7, '25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276', 'checks_gpu0', 6949, 8),\n        'prod_formal': (W2,"),
    ("    put('tools/' + prog, swap(source(*OTHER['ledger']), [(SEED7, seed, 1), ('GPU1 s07 binding', 'GPU1 %s binding' % tag, 1)], 'ledger program'))\n",
     "    cfg0 = put('payload/EVAL_%s_118_GPU0.json' % nn, swap((out / ('payload/EVAL_%s_118_GPU1.json' % nn)).read_text(encoding='utf-8'), [(G1, G0, 1)], 'eval GPU0'), keep=1)\n"
     "    put('tools/' + prog, swap(two_cards(source(*OTHER['ledger'])), [(SEED7, seed, 1), ('118 s07 binding', '118 %s binding' % tag, 1)], 'ledger program'))\n"
     "    put('tools/judge_k4.py', (Path(__file__).resolve().parent / 'judge_k4.py').read_text(encoding='utf-8').replace('_s08', '_' + tag))\n"),
    ("        put('remote/%s_%s.sh' % (rd, tag), t.replace(", "        g = '$P/log/checks_gpu0_s07_w2'\n"
     "        more = ('echo \"== two-card control\"; cat %s/chain.log %s/K4_JUDGE.out 2>/dev/null; grep -h \"^RESULT \\\\|^CMP \" %s/*.out %s/cmp/*.out 2>/dev/null | sed \"s/^/GPU0 /\"\\n' % (g, g, g, g) if rd != 'read_prod' else\n"
     "                'echo \"== after production\"; cat $L/after.log 2>/dev/null; cat $P/full_compare_s07/FULL.out 2>/dev/null | grep -v SELFTEST | cut -c1-1500; cd $P/cause_full_s07 2>/dev/null && cat RUN.log PLAN.out MERGE.out JUDGE_FULL.out 2>/dev/null | cut -c1-500\\n')\n"
     "        t = swap(t, [('echo READ_END', more + 'echo READ_END', 1)], rd)\n"
     "        put('remote/%s_%s.sh' % (rd, tag), t.replace("),
    ("        t = source(folder / (k + '_s07.json'), want)\n", "        first = k.replace('gpu0_', 'gpu1_')                            # the GPU0 checks are the GPU1 checks of seed 07 on the other card\n        t = source(folder / (first + '_s07.json'), want)\n"),
    ("('WEIGHTS_07_', 'WEIGHTS_%s_' % nn, 1)], k)\n        if k == 'gpu1_originals':\n",
     "('WEIGHTS_07_', 'WEIGHTS_%s_' % nn, 1)], k)\n        if first != k:\n            t = swap(t, [('gpu1_', 'gpu0_', 4), (G1, G0, 1), ('_118_GPU1.json', '_118_GPU0.json', 1), (cfg, cfg0, 1)], k)\n"
     "        if k == 'prod_certificate':\n            d = json.loads(t)\n            d['second_card'] = dict(gpu_uuid=G0, formal_config=d['formal_config'].replace('_GPU1.json', '_GPU0.json'), formal_config_sha256=cfg0, workers=workers)\n"
     "            t = json.dumps(d, sort_keys=True, indent=1) + '\\n'\n        if k == 'gpu1_originals':\n"),
    ("json.loads(source(folder / (k + '_s07.json'), want)), json.loads(t)", "json.loads(source(folder / (first + '_s07.json'), want)), json.loads(t)"),
    ("| ({'workers'} if k == 'gpu1_originals' else set())\n", "| ({'workers'} if k == 'gpu1_originals' else {'gpu_uuid'} if first != k else {'second_card'} if k == 'prod_certificate' else set())\n"),
    ("old_checks_set='none', diag_mib=14336,", "old_checks_set='none', diag_mib=14336, second_mib=JOBS['prod_certificate'][3],"),
    ("dict(to='payload/EVAL_%s_118_GPU1.json' % nn, **here('payload/EVAL_%s_118_GPU1.json' % nn)),\n",
     "dict(to='payload/EVAL_%s_118_GPU1.json' % nn, **here('payload/EVAL_%s_118_GPU1.json' % nn)),\n"
     "                         dict(to='payload/EVAL_%s_118_GPU0.json' % nn, **here('payload/EVAL_%s_118_GPU0.json' % nn)), dict(to='tools/judge_k4.py', **here('tools/judge_k4.py')),\n"),
]
SET = [
    ("usage: python -B make_set.py CONFIG.json OUT_DIR        (OUT_DIR new)\n", "usage: python -B make_set_r3.py CONFIG.json OUT_DIR        (OUT_DIR new)\n"),
    ('without "release_doc" no production start is written."""\n', 'without "release_doc" no production start is written.\n'
     'r3 of make_set_r2.py: a second check chain on GPU0 for the two-card control; the certificate uses GPU0 too if that control passed and GPU0 has the memory; after both\n'
     'read-backs the full comparison and then the double-precision cause run of supplement 01 start by themselves (after_prod_TAG.sh)."""\n'),
    ("HERE = Path(__file__).resolve().parent\nT5 = HERE.parents[2]\n", "HERE = Path(__file__).resolve().parent\nT5 = HERE.parents[2]\nsys.path.insert(0, str(HERE.parent / 'supp01/tools'))\nimport make_diag_full  # noqa: E402\nimport make_start  # noqa: E402\n"),
    ("CARD = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'\n", "CARD = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'\nCARD0 = 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151'\n"
     "OWN = {'plan_cause.py': 'ee5251cdde6873d5246fc40cc1a2bac869233a11f3bf5ea00a2c912da642fb5b', 'merge_cause.py': '7da3366842fb9ffdd4f95ff3290b13cc78ac9a28a414628e33d1885d47cb9a15',\n"
     "       'full_compare_r2.py': '0e9b8e4b93d6f7694f2b54e40f37d25f9a540b6db6815934117244c128c6913b', 'top1_gap.py': 'f08e0d197af12bcc7c15649537c78da030792837e617a65798ae0cde5e08fff8',\n"
     "       'run_cause.tpl.sh': 'a421b30757540656bec1d73aa5e865e26a10db44fd552042cca6b2ddd4aa78b1'}\n"),
    ("def put(path, text):\n", "def own(name):\n    b = (HERE / name).read_bytes()\n    if sha(b) != OWN[name]:\n        sys.exit('REFUSED: program ' + name)\n    return b\n\n\ndef put(path, text):\n"),
    ("or d['gpu_uuid'] != CARD:\n", "or d['gpu_uuid'] != (CARD0 if j['set'] == 'checks_gpu0' else CARD):\n"),
    ("    prods = [k for k, j in jobs.items() if j['set'] == 'prod']\n", "    prods = [k for k, j in jobs.items() if j['set'] == 'prod']\n    gpu0, checks0 = [k for k, j in jobs.items() if j['set'] == 'checks_gpu0'], 'checks_gpu0_%s_w2' % tag\n"),
    ("        (' checks_gpu1) CARD=', ' %s) CARD=' % checks), seedline,", "        (' checks_gpu1) CARD=', ' %s) CARD=' % checks), (' checks_gpu0) CARD=', ' %s) CARD=' % checks0), seedline,\n"
     "        ('done < \"$P/jobs/$SET/ORDER.txt\"\\ncompare\\n', '''done < \"$P/jobs/$SET/ORDER.txt\"\n"
     "if [ \"$SET\" = %s ]; then           # the two-card control needs the same two ledgers from GPU1\n"
     "  for I in $(seq 1 1440); do\n"
     "    if [ -f $O/gpu1_formal_off_%s/LEDGER.jsonl ] && [ -f $O/gpu1_cert_off_%s/LEDGER.jsonl ]; then break; fi\n"
     "    [ -f $P/log/%s/CHAIN_DONE ] && break\n"
     "    sleep 60\n"
     "  done\n"
     "fi\n"
     "compare\n"
     "if [ \"$SET\" = %s ]; then\n"
     "  env $ENVV CUDA_VISIBLE_DEVICES= $PY -B tools/judge_k4.py $L/cmp/K4f.json $L/cmp/K4c.json $L/K4_PASS.txt > $L/K4_JUDGE.out 2>&1\n"
     "  RC=$?\n"
     "  echo \"$(date -Is) K4_JUDGE_EXIT $RC\"\n"
     "fi\n''' % (checks0, tag, tag, checks, checks0)),"),
    ("    put(out / 'jobs' / checks / 'ORDER.txt', order)\n", "    put(out / 'jobs' / checks / 'ORDER.txt', order)\n    put(out / 'jobs' / checks0 / 'ORDER.txt', ''.join('%s %s %d\\n' % (k, jobs[k]['sha256'], jobs[k]['mib']) for k in gpu0))\n"
     "    put(out / 'jobs' / checks0 / 'PAIRS.txt', ''.join('%s pair gpu1_%s_%s gpu0_%s_%s\\n' % (k, x, tag, x, tag) for k, x in (('K4f', 'formal_off'), ('K4c', 'cert_off'))))\n"),
    ("('while read -r JOB SHA CORE; do', 'while read -r JOB SHA CORE MIB; do'),", "('while read -r JOB SHA CORE; do', 'while read -r JOB SHA CORE MIB SECOND; do'),\n"
     "        ('  WAITS=0\\n', '  [ -f $P/log/%s/K4_PASS.txt ] || SECOND=0          # the second card only after the two-card control\\n  WAITS=0\\n' % checks0),\n"
     "        ('then FAILS=$((FAILS+1)); sleep 10;', 'then FAILS=$((FAILS+1)); SECOND=0; sleep 10;'), ('waits $WAITS failures $FAILS\"', 'waits $WAITS failures $FAILS second_card_mib $SECOND\"'),"),
    ("--gpu-increment-mib \"$MIB\"' % prog)], out)\n    put(out / 'jobs' / prod / 'ORDER.txt', ''.join('%s %s %s %d\\n' % (k, jobs[k]['sha256'], jobs[k]['core'], jobs[k]['mib']) for k in prods))\n",
     "--gpu-increment-mib \"$MIB\" --second-increment-mib \"$SECOND\"' % prog)], out)\n    put(out / 'jobs' / prod / 'ORDER.txt', ''.join('%s %s %s %d %d\\n' % (k, jobs[k]['sha256'], jobs[k]['core'], jobs[k]['mib'], c['second_mib'] if b'\"second_card\"' in jobs[k]['raw'] else 0) for k in prods))\n"),
    ("    put(out / ('tools/readback_%s.sh' % tag), '\\n'.join(rb) + '\\n')\n",
     "    put(out / ('tools/readback_%s.sh' % tag), '\\n'.join(rb) + '\\n')\n"
     "    after = after_production(c, tag, seed, checks, prod, jobs, out, name)\n"),
    ("'  echo \"$(date -Is) %s READBACK_EXIT $?\"' % k,", "'  RC=$?', '  echo \"$(date -Is) %s READBACK_EXIT $RC\"' % k,"),      # $(date) resets $? before it is printed
    ("def main(cfg_path, out):\n", '''def once(s, pairs):
    for a, b in pairs:
        if s.count(a) != 1:
            sys.exit('REFUSED: %d times %r' % (s.count(a), a[:70]))
        s = s.replace(a, b)
    return s


def memory_fix(s):
    """Keep one action's map selection, not a view that holds its whole batch in host memory (seed 07 reached 67 GB, seed 06 was killed, 2026-12-24)."""
    return once(s, [("chosen[t_] = [x[m] for x in sel.layers]", "chosen[t_] = [x[m].clone() for x in sel.layers]")])


def careful(run):
    """Owner, 2026-12-24: a killed part is not run again as it was; a part starts with 80 GiB of host memory available."""
    return once(run, [
        ('  WAITS=0; FAILS=0\\n', """  WAITS=0; FAILS=0; HOST=0
  while [ "$(awk '/^MemAvailable:/{print int($2/1048576)}' /proc/meminfo)" -lt 80 ]; do
    [ $HOST -eq 0 ] && echo "$(date -Is) $NAME waits for host memory"
    HOST=$((HOST+1)); [ $HOST -lt 1440 ] || end "STOPPED: $NAME host memory" 1
    sleep $PAUSE
  done
"""),
        ('    RC=$?\\n    if [ $RC -eq 4 ]', '    RC=$?\\n    [ $RC -eq 137 ] && end "STOPPED: $NAME killed (137), not run again" 1\\n    if [ $RC -eq 4 ]')])


def after_production(c, tag, seed, checks, prod, jobs, out, name):
    """Full comparison, then the cause run of supplement 01: {path below $P: bytes}."""
    full, cause = 'full_compare_%s' % tag, 'cause_full_%s' % tag
    s = (out / ('tools/diag_float64_%s.py' % tag)).read_text(encoding='utf-8')
    for a, b in make_diag_full.BOTH:
        if s.count(a) != 1:
            sys.exit('REFUSED: diagnosis program has %d of %r' % (s.count(a), a[:60]))
        s = s.replace(a, b)
    s = memory_fix(s)
    put(out / ('tools/diag_full_%s.py' % tag), s)
    j = lambda k, group: 'jobs/%s/%s.json' % (group, k)
    f, g, h = 'prod_formal_' + tag, 'prod_certificate_' + tag, name('formal_off')
    if own('run_cause.tpl.sh') != (HERE.parent / 'supp01/tools/run_cause.tpl.sh').read_bytes():
        sys.exit('REFUSED: run template')
    run = make_start.run_script(dict(TAG=tag, SEED=seed, CARD=CARD, PROCS='5', LISTED='$(cat LISTED.txt)', PART_S='1500', JOB_A=j(f, prod), SHA_A=jobs[f]['sha256'], JOB_B=j(g, prod), SHA_B=jobs[g]['sha256'],
                                     JOB_C=j(h, checks), SHA_C=jobs[h]['sha256']))
    run = careful(run)
    put(out / 'tools/run_cause.sh', run)
    put(out / 'tools/listed_count.py', '"""Prints how many actions of a full_compare_r2.py result are above 1 mm over the 64 trajectories, and how many change Top-1."""\\nimport json\\nimport sys\\nd = json.load(open(sys.argv[1], encoding=\\'utf-8\\'))\\nprint(d[\\'all64_above_1mm\\'], d[\\'top1_changes\\'])\\n')
    a = """# after both read-backs of the production: full comparison (CPU), then the double-precision cause run (GPU1).  Once; both folders keep their results.
P=%s
L=%s
PY=%s
S=%s
exec 9> $P/%s/AFTER.lock
flock -n 9 || { echo "another run is alive"; exit 9; }
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for I in $(seq 1 11520); do
  grep -q "prod_certificate_$S \\\\(READBACK_EXIT\\\\|NOT_READ_BACK\\\\)" $P/log/%s/readback.log 2> /dev/null && break
  sleep 60
done
for K in prod_formal_$S prod_certificate_$S; do
  grep -q "$K READBACK_EXIT 0$" $P/log/%s/readback.log || { echo "$(date -Is) AFTER_END STOPPED: $K was not read back"; exit 1; }
done
cd $P/%s || exit 2
if [ ! -f FULL_formal_vs_certificate_$S.json ]; then
  echo "$(date -Is) full start"
  nice -n 10 $PY -B full_compare_r2.py $L/prod_formal_$S $L/prod_certificate_$S formal_vs_certificate_$S FULL_formal_vs_certificate_$S.json 6 windows=2915 actions=2563170 labels_read=False > FULL.out 2>&1
  RC=$?
  echo "$(date -Is) FULL_EXIT $RC"
  [ $RC -eq 0 ] || { echo "$(date -Is) AFTER_END STOPPED: full comparison"; exit 1; }
fi
read -r LISTED CHANGED < <($PY -B listed_count.py FULL_formal_vs_certificate_$S.json | tr -d '\\\\r')
echo "$(date -Is) listed above 1 mm $LISTED, Top-1 changes $CHANGED"
if [ "$LISTED" = 0 ] && [ "$CHANGED" = 0 ]; then echo "$(date -Is) AFTER_END NOTHING_TO_TEST"; exit 0; fi
cd $P/%s || exit 2
echo "$LISTED" > LISTED.txt
bash run.sh >> RUN.log 2>&1 < /dev/null
RC=$?
echo "$(date -Is) AFTER_END CAUSE_EXIT $RC"
exit $RC
""" %% (P, L, PY, tag, cause, prod, prod, full, cause)
    put(out / ('tools/after_prod_%s.sh' %% tag), a)
    t = lambda n: (out / 'tools' / n).read_bytes()
    files = {'tools/after_prod_%s.sh' %% tag: a.encode(), cause + '/run.sh': run.encode(), cause + '/diag_full_%s.py' %% tag: s.encode(), cause + '/diag_map_selection_%s.py' %% tag: t('diag_map_selection_%s.py' %% tag),
             cause + '/judge_float64_r2.py': original('tools/judge_float64_r2.py').encode(), full + '/listed_count.py': t('listed_count.py')}
    files.update({cause + '/' + n: own(n) for n in ('plan_cause.py', 'merge_cause.py')})
    files.update({full + '/' + n: own(n) for n in ('full_compare_r2.py', 'top1_gap.py')})
    files.update({d + '/compare_ledgers.py': original('tools/compare_ledgers.py').encode() for d in (full, cause)})
    return dict(files=files, folders=[full, cause])


def main(cfg_path, out):
'''.replace('%%', '%')),
    ("    for k in new_checks:\n        files['jobs/%s/%s.json' % (checks, k)] = jobs[k]['raw']\n",
     "    for k in new_checks:\n        files['jobs/%s/%s.json' % (checks, k)] = jobs[k]['raw']\n"
     "    for f in ('ORDER.txt', 'PAIRS.txt'):\n        files['jobs/%s/%s' % (checks0, f)] = (out / 'jobs' / checks0 / f).read_bytes()\n    for k in gpu0:\n        files['jobs/%s/%s.json' % (checks0, k)] = jobs[k]['raw']\n"),
    ("    s = first + ['test ! -e %s/%s' % (O, k) for k in new_checks] + ['test ! -e ctl/%s' % k for k in new_checks]\n", "    s = first + ['test ! -e %s/%s' % (O, k) for k in new_checks + gpu0] + ['test ! -e ctl/%s' % k for k in new_checks + gpu0]\n"),
    ("    s += ['mkdir log/%s jobs/%s %s' % (checks, checks, diag)] + carry(files)\n", "    s += ['mkdir log/%s jobs/%s %s log/%s jobs/%s' % (checks, checks, diag, checks0, checks0)] + carry(files)\n"),
    ("          'echo \"CHAIN_PID $!\"', 'sleep 60', 'cat log/%s/chain.log' % checks,", "          'echo \"CHAIN_PID $!\"', 'setsid nohup bash tools/chain_checks_%s.sh %s > log/%s/chain.log 2>&1 < /dev/null &' % (tag, checks0, checks0), 'echo \"GPU0_CHAIN_PID $!\"',\n"
     "          'sleep 60', 'cat log/%s/chain.log log/%s/chain.log' % (checks, checks0),"),
    ("    for k in prods:\n        if jobs[k]['sha256'].encode() not in doc:\n", "    files.update(after['files'])\n    for k in prods:\n        if jobs[k]['sha256'].encode() not in doc:\n"),
    ("'mkdir -p release', 'mkdir log/%s jobs/%s' % (prod, prod)]", "'mkdir -p release', 'mkdir log/%s jobs/%s %s' % (prod, prod, ' '.join(after['folders']))]"),
    ("'echo \"READBACK_PID $!\"', 'sleep 100',", "'echo \"READBACK_PID $!\"',\n          'setsid nohup bash tools/after_prod_%s.sh > log/%s/after.log 2>&1 < /dev/null &' % (tag, prod), 'echo \"AFTER_PID $!\"', 'sleep 100',"),
]
if __name__ == '__main__':
    derive('make_seed_r3.py', '323297d39797dcd0749f188917811afb47f319bae321b8a2e4dcc9f54754ca69', 'make_seed_r4.py', SEED)
    derive('make_set_r2.py', 'a4d25a014416d6d67d9e83383c749887860371cbc1fcaeddd7b5adcf6fc5e215', 'make_set_r3.py', SET)
