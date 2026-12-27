"""Writes everything of one MTR nuPlan seed that depends on its checkpoint, from the seed-07 files (bound by digest).  Starts nothing.
usage: python -B make_seed_r5.py CHECKPOINT.json OUT_DIR(new)
r5 of make_seed_r4.py: the checkpoint is the copy on 118's own disk, digest and every tensor checked by prep_ckpt_s08.py; the Lab Drive folder of this attempt is 20261008/a0002.
r4 of make_seed_r3.py: the ledger program can use a second card (two_card_ledger.py), two checks run on GPU0 (two-card control), the certificate job names GPU0 as its second card.
CHECKPOINT.json: {"seed": 20261008, "run_id": 32 hex, "weights": path of the epoch-40 copy on 118's own disk, "weights_sha256": 64 hex}
Next: python -B make_set_r3.py OUT_DIR/config_sNN.json SET_DIR(new).  release_doc stays empty until the release for this seed exists."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from two_card_ledger import two_cards  # noqa: E402

X = Path(__file__).resolve().parents[1]
T5 = X.parents[1]
N = T5 / 'cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222'
W2 = T5 / 'cl1332_mtr_nuplan_118/jobs_w2'
C7, P7 = N / 's07/prod_r1/jobs/checks_gpu1_s07', N / 's07/unreleased/prod_s07_gpu1'
SEED7, RUN7 = '20261007', '15404687ffde446a8234d0bc8a30dbfa'
CK7 = '298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b'
WEIGHTS7 = '/home/thsxw/labdrive_home/mtr_formal/nuplan/20261007/epoch=040-b15404687ffde446a.ckpt.replica'
CFG7 = '48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2'
G1, G0 = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8', 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151'
sha = lambda b: hashlib.sha256(b).hexdigest()
# job: source file, digest, set, increment in MiB (07's signed values; the four 128-batch sets with two workers), workers before and after
JOBS = {'gpu1_future128': (W2, 'd9290838a95d9e7d62032c30e7a6d2d0cb60c4d3e08269302eec6eed8fef8f09', 'checks_new', 13312, 2),
        'gpu1_formal_off': (W2, '3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f', 'checks_new', 13312, 2),
        'gpu1_cert_off': (C7, '25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276', 'checks_new', 6949, 8),
        'gpu1_formal_perm': (W2, '2b814a72213d4e429b22df1e21e6b23f1fd4297470787b9c76ab8dd284dae9c5', 'checks_new', 13312, 2),
        'gpu1_formal_batch64': (C7, 'c1e65d2c7ac88c0fba6d6e018d7562a4e42c2e522ed6963a99e5f2853140f29f', 'checks_new', 10985, 3),
        'gpu1_future1': (C7, 'b175f0a361464bd131935ec8fa7047641f0b60d21b6a40f33f38483d0d2fcc2b', 'checks_new', 2623, 3),
        'gpu1_originals': (C7, '99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda', 'checks_new', 13312, 3),
        'gpu0_formal_off': (W2, '3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f', 'checks_gpu0', 13312, 2),
        'gpu0_cert_off': (C7, '25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276', 'checks_gpu0', 6949, 8),
        'prod_formal': (W2, '50e1d4a540c62f3efedb7b61d405c7c508af8a1dde0666dd649c1e49900ed363', 'prod', 13568, 2),
        'prod_certificate': (P7, '954689da35c6b21d8a906576afb8ad49fa3d57a058928d5ee5c50ca7b35cdcf2', 'prod', 8192, 8)}
OTHER = {'weights': (N / 'a1_rebind_01/replacement/payload/WEIGHTS_07_E40.json', '8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7'),
         'a1': (N / 'a1_rebind_01/replacement/payload/A1_DERIVED_FROM_06_SEED07.json', 'b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb'),
         'eval': (N / 's07/prod_r1/payload/EVAL_07_118_GPU1.json', CFG7),
         'ledger': (N / 'resource07/ledger_4090_s07_pc.py', '9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79'),
         'judge': (N / 's07/prod_r1/tools/judge07.py', 'c0620b9b')}


def source(path, want):
    b = path.read_bytes()
    if not sha(b).startswith(want):
        sys.exit('REFUSED: source ' + path.name)
    return b.decode('utf-8')


def swap(text, pairs, what):
    """Each pair is (old, new, how many times it must occur)."""
    for a, b, n in pairs:
        if text.count(a) != n:
            sys.exit('REFUSED: %s has %d of %r, expected %d' % (what, text.count(a), a[:60], n))
        text = text.replace(a, b)
    return text


def main(ck_path, out):
    c, out = json.loads(Path(ck_path).read_text(encoding='utf-8')), Path(out).resolve()
    seed = str(c['seed'])
    if not (re.fullmatch('202610(0[89]|[1-9]\\d)', seed) and re.fullmatch('[0-9a-f]{32}', c['run_id']) and re.fullmatch('[0-9a-f]{64}', c['weights_sha256'])
            and c['weights'] == '/home/thsxw/mtr_eval_118_20261212/prod_r1/ckpt_%s_local/epoch=040-b%s.ckpt' % ('s' + seed[-2:], c['run_id'][:16])):
        sys.exit('REFUSED: checkpoint description')
    nn, tag = seed[-2:], 's' + seed[-2:]
    prog = 'ledger_4090_%s_pc.py' % tag
    out.mkdir(parents=True)
    made = {}

    def put(rel, text, keep=0):
        if keep != text.count(SEED7):
            sys.exit('REFUSED: %s names the seed 07 %d times' % (rel, text.count(SEED7)))
        for old in (RUN7, CK7, '_s07', '_07_', 'SEED07', CFG7):
            if old in text:
                sys.exit('REFUSED: %s still holds %s' % (rel, old))
        p = out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, 'xb') as f:
            f.write(text.encode('utf-8'))
        made[rel] = sha(text.encode('utf-8'))
        return made[rel]

    a1 = 'A1_DERIVED_FROM_06_SEED%s.json' % nn
    put('payload/' + a1, swap(source(*OTHER['a1']), [('"seed":' + SEED7, '"seed":' + seed, 1)], a1))
    put('payload/WEIGHTS_%s_E40.json' % nn, swap(source(*OTHER['weights']), [('SEED07', 'SEED' + nn, 1), (WEIGHTS7, c['weights'], 1), (RUN7, c['run_id'], 1), (CK7, c['weights_sha256'], 1)], 'weights'))
    cfg = put('payload/EVAL_%s_118_GPU1.json' % nn, swap(source(*OTHER['eval']), [('"value": ' + SEED7, '"value": ' + seed, 2), ('"PYTHONHASHSEED": "' + SEED7, '"PYTHONHASHSEED": "' + seed, 1)], 'eval'), keep=1)
    cfg0 = put('payload/EVAL_%s_118_GPU0.json' % nn, swap((out / ('payload/EVAL_%s_118_GPU1.json' % nn)).read_text(encoding='utf-8'), [(G1, G0, 1)], 'eval GPU0'), keep=1)
    put('tools/' + prog, swap(two_cards(source(*OTHER['ledger'])), [(SEED7, seed, 1), ('118 s07 binding', '118 %s binding' % tag, 1)], 'ledger program'))
    put('tools/judge_k4.py', (Path(__file__).resolve().parent / 'judge_k4.py').read_text(encoding='utf-8').replace('_s08', '_' + tag))
    put('tools/judge%s.py' % nn, swap(source(*OTHER['judge']), [('"""07 identity', '"""%s identity' % nn, 1), (CK7, c['weights_sha256'], 1), ('_s07', '_' + tag, 9)], 'judge'))
    for rd in ('read_checks', 'read_prod', 'wait_checks'):
        t = (X / 'remote' / (rd + '_s07.sh')).read_bytes().decode('utf-8')
        g = '$P/log/checks_gpu0_s07_w2'
        more = ('echo "== two-card control"; cat %s/chain.log %s/K4_JUDGE.out 2>/dev/null; grep -h "^RESULT \\|^CMP " %s/*.out %s/cmp/*.out 2>/dev/null | sed "s/^/GPU0 /"\n' % (g, g, g, g) if rd != 'read_prod' else
                'echo "== after production"; cat $L/after.log 2>/dev/null; cat $P/full_compare_s07/FULL.out 2>/dev/null | grep -v SELFTEST | cut -c1-1500; cd $P/cause_full_s07 2>/dev/null && cat RUN.log PLAN.out MERGE.out JUDGE_FULL.out 2>/dev/null | cut -c1-500\n')
        t = swap(t, [('echo READ_END', more + 'echo READ_END', 1)], rd)
        put('remote/%s_%s.sh' % (rd, tag), t.replace('s07', tag).replace('seed 07', 'seed ' + nn).replace('judge07', 'judge' + nn))
    jobs = {}
    for k, (folder, want, group, mib, workers) in JOBS.items():
        first = k.replace('gpu0_', 'gpu1_')                            # the GPU0 checks are the GPU1 checks of seed 07 on the other card
        t = source(folder / (first + '_s07.json'), want)
        n = t.count('_s07')
        t = swap(t, [('_s07', '_' + tag, n), ('"seed": ' + SEED7, '"seed": ' + seed, 1), (CK7, c['weights_sha256'], 1), ('EVAL_07_', 'EVAL_%s_' % nn, 1), (CFG7, cfg, 1), ('WEIGHTS_07_', 'WEIGHTS_%s_' % nn, 1)], k)
        if first != k:
            t = swap(t, [('gpu1_', 'gpu0_', 4), (G1, G0, 1), ('_118_GPU1.json', '_118_GPU0.json', 1), (cfg, cfg0, 1)], k)
        if k == 'prod_certificate':
            d = json.loads(t)
            d['second_card'] = dict(gpu_uuid=G0, formal_config=d['formal_config'].replace('_GPU1.json', '_GPU0.json'), formal_config_sha256=cfg0, workers=workers)
            t = json.dumps(d, sort_keys=True, indent=1) + '\n'
        if k == 'gpu1_originals':
            t = swap(t, [('"workers": 3', '"workers": 2', 1)], k)
            workers = 2
        old, new = json.loads(source(folder / (first + '_s07.json'), want)), json.loads(t)
        differ = {x for x in set(old) | set(new) if old.get(x) != new.get(x)}
        may = {'name', 'ctl', 'spool', 'out', 'release', 'seed', 'checkpoint_sha256', 'formal_config', 'formal_config_sha256', 'lineage'} | ({'workers'} if k == 'gpu1_originals' else {'gpu_uuid'} if first != k else {'second_card'} if k == 'prod_certificate' else set())
        if new['workers'] != workers or differ - may or new['name'] != k + '_' + tag:
            sys.exit('REFUSED: job fields ' + k)
        digest = put('jobs/%s_%s.json' % (k, tag), t)
        jobs[k + '_' + tag] = dict(set=group, mib=mib, path=str(out / ('jobs/%s_%s.json' % (k, tag))), sha256=digest)
    here = lambda rel: dict(path=str(out / rel), sha256=made[rel])
    config = dict(tag=tag, seed=c['seed'], ledger_program=prog, ledger_program_path=str(out / ('tools/' + prog)), ledger_program_sha256=made['tools/' + prog],
                  windows_sha256='9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931', old_checks_set='none', diag_mib=14336, second_mib=JOBS['prod_certificate'][3], release_doc='', release_doc_sha256='', release_receipt='',
                  must_exist=[c['weights']], jobs=jobs,
                  carry=[dict(to='tools/' + prog, **here('tools/' + prog)), dict(to='payload/EVAL_%s_118_GPU1.json' % nn, **here('payload/EVAL_%s_118_GPU1.json' % nn)),
                         dict(to='payload/EVAL_%s_118_GPU0.json' % nn, **here('payload/EVAL_%s_118_GPU0.json' % nn)), dict(to='tools/judge_k4.py', **here('tools/judge_k4.py')),
                         dict(to='../payload/' + a1, **here('payload/' + a1)), dict(to='../payload/WEIGHTS_%s_E40.json' % nn, **here('payload/WEIGHTS_%s_E40.json' % nn))])
    with open(out / ('config_%s.json' % tag), 'xb') as f:
        f.write((json.dumps(config, indent=1) + '\n').encode('utf-8'))
    for k, v in sorted(made.items()):
        print(v, k)


if __name__ == '__main__':
    main(*sys.argv[1:])
