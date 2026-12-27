"""Fill run_cause.tpl.sh for one seed (imported by the tests too) and write START_CAUSE_FULL.sh for 118.   usage: python -B make_start.py OUT_DIR"""
import hashlib
import re
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()
GPU0, GPU1 = 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151', 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
CONF = {
    's07': dict(TAG='s07', SEED='20261007', CARD=GPU1, PROCS='5', LISTED='2475', PART_S='1500', JOB_A='jobs/prod_s07_gpu1/prod_formal_s07.json', SHA_A='50e1d4a540c62f3efedb7b61d405c7c508af8a1dde0666dd649c1e49900ed363',
                JOB_B='jobs/prod_s07_gpu1/prod_certificate_s07.json', SHA_B='954689da35c6b21d8a906576afb8ad49fa3d57a058928d5ee5c50ca7b35cdcf2',
                JOB_C='jobs/checks_gpu1_s07_w2/gpu1_formal_off_s07.json', SHA_C='3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f'),
    's06': dict(TAG='s06', SEED='20261006', CARD=GPU0, PROCS='5', LISTED='2127', PART_S='1500', JOB_A='jobs/prod_s06_gpu1/prod_formal_s06.json', SHA_A='5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06',
                JOB_B='jobs/prod_s06_gpu1/prod_certificate_s06.json', SHA_B='357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed',
                JOB_C='jobs/checks_gpu0/gpu0_formal_off_s06.json', SHA_C='e97e71a24837aa6597d56de0d0a8d81598c0ccf25d25256d68d94f062b09d18c')}
SELECT = {'s07': ('diag_64_s07_w2/diag_map_selection_s07.py', '95232e590b56c84c44deb3b7ea312e01fd93dd0f9f5a63cb7c36d087371ac690'),
          's06': ('diag_64k7/diag_map_selection_r2.py', 'd6fc56b9b739b155071afef90df80fbfad6c2cd8949a71fc78f0a5f92b7ec537')}
SITE = [('tools/compare_ledgers.py', '8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d'), ('diag_64k7/judge_float64_r2.py', '85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f')]
CHECK = {'tools/ledger_4090_s07_pc.py': '9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79', 'tools/ledger_4090_r2.py': '6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e',
         'full_compare_s07/FULL_formal_vs_certificate_s07.json': '3f224d99df2f6b10178ba8bfbe8f082d0bbfe2d69f1a7848dbea46d61a1d7bad', 'full_compare_s06/FULL_formal_vs_certificate_s06.json': '668aa599e9bb14d193f81d37b5a0141c9518c69080da8b0723e65c28954399b2'}


def run_script(conf):
    s = (H / 'run_cause.tpl.sh').read_text(encoding='utf-8')
    for k, v in conf.items():
        if '@%s@' % k not in s:
            raise SystemExit('no place for ' + k)
        s = s.replace('@%s@' % k, v)
    if re.search(r'@[A-Z_]+@', s):
        raise SystemExit('left open: %s' % re.findall(r'@[A-Z_]+@', s))
    return s


def start(tags=('s07', 's06'), laid=()):
    """laid: folders an earlier start filled but never ran; they are checked by digest and not written again"""
    L = ['nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader',
         '# cause run over the full comparison, supplement 01: seed 07 on GPU1, seed 06 on GPU0.  Label-free; the stored ledgers are read only.  Sent once.', 'set -euo pipefail', 'umask 077', 'date -Is',
         '[ "$(hostname)" = newslab-118-server ]', 'P=/home/thsxw/mtr_eval_118_20261212/prod_r1', 'cd $P', 'for s in %s; do test ! -e cause_full_$s; done' % ' '.join(t for t in tags if t not in laid),
         'for s in %s; do test -d cause_full_$s; test ! -e cause_full_$s/RUN.log; test ! -e cause_full_$s/PLAN.json; done' % ' '.join(laid),
         '[ "$(df --output=avail -k $P | tail -n 1)" -ge 41943040 ]', "sha256sum -c <<'EOF_S'"]
    L += ['%s  %s' % (v, k) for k, v in CHECK.items() if any(t in k or k.endswith('r2.py') for t in tags)]
    L += ['%s  %s' % (CONF[t]['SHA_' + j], CONF[t]['JOB_' + j]) for t in tags for j in 'ABC'] + ['EOF_S']
    for t in tags:
        L += ([] if t in laid else ['mkdir $P/cause_full_%s' % t]) + ['cd $P/cause_full_%s' % t] + ([] if t in laid else ['cp $P/%s .' % p for p, _ in SITE + [SELECT[t]]])
        own = {n: (H / n).read_text(encoding='utf-8') for n in ('plan_cause.py', 'merge_cause.py', 'diag_full_%s.py' % t)}
        own['run.sh'] = run_script(CONF[t])
        for i, (n, s) in enumerate(() if t in laid else own.items()):
            L += ["cat > %s <<'EOF_%d'" % (n, i), s.rstrip('\n'), 'EOF_%d' % i]
        L += ["sha256sum -c <<'EOF_S'"] + ['%s  %s' % (h, Path(p).name) for p, h in SITE + [SELECT[t]]] + ['%s  %s' % (sha((s.rstrip('\n') + '\n').encode()), n) for n, s in own.items()] + ['EOF_S']
    for t in tags:
        L += ['cd $P/cause_full_%s' % t, 'setsid nohup bash run.sh > RUN.log 2>&1 < /dev/null &', 'echo "RUN_PID %s $!"' % t]
    L += ['sleep 20', 'cd $P', 'for s in %s; do echo "== $s"; cat cause_full_$s/RUN.log; cat cause_full_$s/PLAN.out cause_full_$s/PLAN.err || true; done' % ' '.join(tags), 'date -Is', 'echo START_DONE']
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    out = Path(sys.argv[1])
    for t in CONF:
        (out / ('run_cause_%s.sh' % t)).write_bytes(run_script(CONF[t]).encode())
    with open(out / 'START_CAUSE_FULL_r3.sh', 'xb') as f:                # r1 (96fc10a9) stopped after filling cause_full_s07: it made the second folder inside the first
        f.write(start(laid=('s07',)).encode())
    for p in sorted(out.glob('*.sh')):
        print(sha(p.read_bytes()), p.name)
