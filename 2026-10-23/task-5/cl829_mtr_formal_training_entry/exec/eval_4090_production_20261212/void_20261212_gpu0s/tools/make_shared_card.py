"""Shared-card variant after the owner's sentence of 2026-12-12 14:13 (a co-tenant is fine when the memory suffices).
Writes tools/ledger_4090_r4.py (from the noise folder's r3), tools/chain_checks_r2.sh, jobs/checks_gpu0s/*, remote/start_checks_gpu0s.sh
and remote/read_checks_r2.sh.  Exact replacements only; refuses to overwrite."""
import hashlib
import json
from pathlib import Path

H = Path(__file__).resolve().parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
R3 = H.parent / 'mtr_noise_20261212/pkg/ledger_4090_r3.py'


def put(p, text):
    if p.exists():
        raise SystemExit('exists: %s' % p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode('utf-8'))
    print(sha(p.read_bytes()), p.relative_to(H).as_posix())


def edit(text, table):
    for a, b in table:
        if text.count(a) != 1:
            raise SystemExit('%d matches: %s' % (text.count(a), a[:80]))
        text = text.replace(a, b)
    return text


raw = R3.read_bytes()
assert sha(raw).startswith('b98bcae8')
r4 = edit(raw.decode('utf-8'), [
    ('r3: kind noise', 'r4: the card may be shared; it must have WORKER_MIB per worker plus MARGIN_MIB free, and the other processes are written into the result.\nr3: kind noise'),
    ("4 the card is not free (nothing started)", "4 the card has too little free memory (nothing started)"),
    ("def card_free(job):\n", "WORKER_MIB = ((1, 870), (64, 3600), (128, 6300))        # measured on 118: 6949/8 at batch 1, 10793/3 at batch 64, 18943/3 at batch 128\nMARGIN_MIB = 2500                                       # left to the other processes on the card\n\n\ndef card_free(job):\n"),
    ("'--query-gpu=memory.used', '--format=csv,noheader,nounits'", "'--query-gpu=memory.free', '--format=csv,noheader,nounits'"),
    ("    return not apps.stdout.strip() and int(mem.stdout) <= 64, 'processes [%s] memory %s MiB' % (apps.stdout.strip().replace('\\n', '; '), mem.stdout.strip())\n",
     "    need = job['workers'] * next(m for b, m in WORKER_MIB if job.get('batch', 128) <= b) + MARGIN_MIB\n"
     "    return int(mem.stdout) >= need, 'other processes [%s] free %s MiB needed %d MiB' % (apps.stdout.strip().replace('\\n', '; '), mem.stdout.strip(), need)\n"),
    ("    if job['mode'] == 'real':\n        free, note = card_free(job)\n", "    note = None\n    if job['mode'] == 'real':\n        free, note = card_free(job)\n"),
    ("program_sha256=sha_file(__file__), labels_read=False)\n", "program_sha256=sha_file(__file__), labels_read=False, card_before=note,\n                  card_after=card_free(job)[1] if job['mode'] == 'real' else None)\n"),
])
put(H / 'tools/ledger_4090_r4.py', r4)
chain = edit((H / 'tools/chain_checks.sh').read_text(encoding='utf-8'), [
    ("Starts nothing on a card that has another process.", "Shared card: the ledger program checks the free memory.  Supersedes chain_checks.sh."),
    (" checks_gpu0) CARD=", " checks_gpu0s) CARD="), ("(SET = checks_gpu1 | checks_gpu0)", "(SET = checks_gpu1 | checks_gpu0s)"),
    ("bash chain_checks.sh SET", "bash chain_checks_r2.sh SET"), ("tools/ledger_4090_r2.py supervise", "tools/ledger_4090_r4.py supervise"), ('echo "card busy, chain ends"', 'echo "too little free memory, chain ends"')])
put(H / 'tools/chain_checks_r2.sh', chain)
d = H / 'jobs/checks_gpu0s'
order = []
for old, new, workers in (('gpu0_formal_off_s06', 'gpu0_formal_off_w1_s06', 1), ('gpu0_cert_off_s06', 'gpu0_cert_off_s06', 8)):
    j = json.loads((H / 'jobs/checks_gpu0' / (old + '.json')).read_text(encoding='utf-8'))
    for k in ('name', 'out', 'ctl', 'spool'):
        j[k] = j[k].replace(old, new)
    j['workers'] = workers
    put(d / (new + '.json'), json.dumps(j, indent=1, sort_keys=True) + '\n')
    order.append('%s %s' % (new, sha((d / (new + '.json')).read_bytes())))
put(d / 'ORDER.txt', '\n'.join(order) + '\n')
put(d / 'PAIRS.txt', 'K4f pair gpu1_formal_off_s06 gpu0_formal_off_w1_s06\nK4c pair gpu1_cert_off_s06 gpu0_cert_off_s06\n')
files = ['tools/ledger_4090_r4.py', 'tools/chain_checks_r2.sh'] + ['jobs/checks_gpu0s/' + p.name for p in sorted(d.iterdir())]
L = ['nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader', 'set -eu', 'P=/home/thsxw/mtr_eval_118_20261212/prod_r1', 'date -Is',
     'test ! -e $P/log/checks_gpu0s', 'test ! -e $P/jobs/checks_gpu0s', 'mkdir -p $P/jobs/checks_gpu0s', 'cd $P']
for i, f in enumerate(files):
    body = (H / f).read_text(encoding='utf-8')
    assert 'EOF_%d' % i not in body and body.endswith('\n')
    L += ['test ! -e %s' % f, "cat > %s <<'EOF_%d'" % (f, i), body[:-1], 'EOF_%d' % i, "echo '%s  %s' | sha256sum -c" % (sha((H / f).read_bytes()), f)]
L += ['sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK', 'mkdir -p log/checks_gpu0s', 'setsid nohup bash tools/chain_checks_r2.sh checks_gpu0s > log/checks_gpu0s/chain.log 2>&1 < /dev/null &', 'echo "CHAIN_PID $!"', 'sleep 45',
      'cat log/checks_gpu0s/chain.log', 'tail -n 4 log/checks_gpu0s/*.out | cut -c1-500', 'tail -c 600 log/checks_gpu0s/*.err', 'nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader',
      'nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader', 'echo START_DONE']
put(H / 'remote/start_checks_gpu0s.sh', '\n'.join(L) + '\n')
put(H / 'remote/read_checks_r2.sh', edit((H / 'remote/read_checks.sh').read_text(encoding='utf-8'), [('for s in checks_gpu1 checks_gpu0; do', 'for s in checks_gpu1 checks_gpu0s; do')]))
