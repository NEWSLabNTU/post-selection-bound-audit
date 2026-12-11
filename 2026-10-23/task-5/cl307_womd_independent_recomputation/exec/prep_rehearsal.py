"""CL307 rehearsal preparation on 241 (label-free; synthetic inputs only; writes only under T/rehearsal).

  python -B -s prep_rehearsal.py T
1. synthetic WOMD-like dataset (cl307_synth; CSVs by the frozen producer adapters.womd_features, constants patched in
   that process only);
2. rehearsal port copy T/rehearsal/port_r: the frozen v3 members with only adapters.py's WOMD constants (root, index /
   cache digests, counts) and config_c.json's input paths / digests repointed to the synthetic data (the formal run
   uses the unmodified extraction);
3. a synthetic 'historical control': one unobserved run of the rehearsal port (C driver, 8 workers) -> CHECKS digest;
4. sup_rehearsal.json (same structure as the formal config, coverage on).
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def main(argv):
    T = argv[1]
    R = os.path.join(T, 'rehearsal')
    formal = json.load(open(os.path.join(T, 'code', 'sup_formal.json'), encoding='utf-8'))
    port = formal['port_dir']
    cl131p, cl162p = os.path.dirname(formal['cl131_dir']), os.path.dirname(formal['cl162_dir'])
    sys.path[:0] = [os.path.join(T, 'code', 'cl307'), cl131p, cl162p]
    import cl307_synth as SY
    root = os.path.join(R, 'synth')
    man = SY.generate(root, 150)
    man = SY.make_csvs(root, man, port, [])
    json.dump(man, open(os.path.join(R, 'SYNTH_MANIFEST.json'), 'x'), indent=1, sort_keys=True)
    pr = os.path.join(R, 'port_r')
    shutil.copytree(port, pr)
    for dp, dn, fn in os.walk(pr):
        for f in fn:
            os.chmod(os.path.join(dp, f), 0o644)
    ad = os.path.join(pr, 'adapters.py')
    src = open(ad, encoding='utf-8').read()
    reps = [('WOMD_ROOT = Path("/mnt/evo/thsxw/womd_eval/formal_v1")', 'WOMD_ROOT = Path(%r)' % root),
            ('    20261006: "a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9",', '    20261006: %r,' % man['seeds']['20261006']['index_sha256']),
            ('    20261007: "e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb",', '    20261007: %r,' % man['seeds']['20261007']['index_sha256']),
            ('WOMD_N = 5858', 'WOMD_N = %d' % man['n']), ('WOMD_ACTIONS = 2505514 - 77678', 'WOMD_ACTIONS = %d' % man['actions_main']),
            ('WOMD_CACHE_SHA = "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"', 'WOMD_CACHE_SHA = %r' % man['cache_index_sha256'])]
    for a, b in reps:
        if a not in src:
            raise SystemExit('rehearsal patch anchor missing: %s' % a[:40])
        src = src.replace(a, b)
    open(ad, 'w', encoding='utf-8', newline='\n').write(src)
    cc = json.load(open(os.path.join(pr, 'config_c.json'), encoding='utf-8'))
    fdir = os.path.join(root, 'cl279_port')
    cc['womd_feature_dir'] = fdir
    cc['womd_files'] = {f: [os.path.join(fdir, f), h] for f, h in man['csv'].items()}
    cc['bound_code_sha256']['adapters.py'] = sha(ad)
    open(os.path.join(pr, 'config_c.json'), 'w', encoding='utf-8', newline='\n').write(json.dumps(cc, indent=1, sort_keys=True) + '\n')
    env = dict(os.environ, PYTHONPATH=cl131p + ':' + cl162p, OMP_NUM_THREADS='4', MKL_NUM_THREADS='4', OPENBLAS_NUM_THREADS='4',
               CUDA_VISIBLE_DEVICES='', PYTHONDONTWRITEBYTECODE='1')
    ctrl = os.path.join(R, 'control')
    rc = subprocess.run([formal['python'], '-B', os.path.join(pr, 'cl298_c.py'), 'run', '--config', os.path.join(pr, 'config_c.json'),
                         '--out', ctrl], env=env, stdout=open(os.path.join(R, 'STAND-IN_control.out'), 'x'),
                        stderr=open(os.path.join(R, 'STAND-IN_control.err'), 'x')).returncode
    if rc != 0:
        raise SystemExit('rehearsal control run rc=%d' % rc)
    csha = sha(os.path.join(ctrl, 'STAND-IN_CHECKS.json'))
    cfg = json.loads(json.dumps(formal))
    cfg.update(work_dir=os.path.join(R, 'work'), coverage=True, port_dir=pr, port_config=os.path.join(pr, 'config_c.json'),
               cache_root=os.path.join(root, 'cache'), cache_index_sha256=man['cache_index_sha256'],
               control_checks=os.path.join(ctrl, 'STAND-IN_CHECKS.json'), control_checks_sha256=csha)
    seeds = {s: {'ledger_root': os.path.join(root, 'phase_b_r3', 'ledger_%s' % s), 'header_sha256': v['header_sha256'],
                 'index_sha256': v['index_sha256'], 'attestation': v['attestation']} for s, v in man['seeds'].items()}
    cfg['ledgers'] = {s: {'root': v['ledger_root'], 'header_sha256': v['header_sha256'], 'index_sha256': v['index_sha256']} for s, v in seeds.items()}
    cfg['csv'] = {f: [os.path.join(fdir, f), h] for f, h in man['csv'].items()}
    cfg['ref'] = dict(formal['ref'], cache_root=cfg['cache_root'], cache_index_sha256=man['cache_index_sha256'], tools_sha256=man['tools_sha256'], seeds=seeds)
    bound = dict(formal['adj']['bound_sha256'])
    bound['adapters.py'] = sha(ad)
    bound['config_c.json'] = sha(os.path.join(pr, 'config_c.json'))
    cfg['adj'] = dict(formal['adj'], csv=cfg['csv'], control_checks=cfg['control_checks'], control_checks_sha256=csha, bound_sha256=bound)
    cfg['count_estimate'] = {'synthetic_scenes': man['n']}
    json.dump(cfg, open(os.path.join(R, 'sup_rehearsal.json'), 'x'), indent=1, sort_keys=True)
    print('CL307-PREP ok synthetic_n=%d control_checks=%s' % (man['n'], csha))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
