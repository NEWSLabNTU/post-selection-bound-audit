"""Build the configs on 241 from the registered reader's own config (bindings/config.json of the 2026-12-06 read) and the
CL436 stand-in run A.  Reads configuration files, registered products' digests and code; opens no label, no locator.
usage: wmo_build_config.py OUT_DIR [FREE_DIR]     (FREE_DIR: finished label-free stage; without it only config_free.json)
"""
import hashlib
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wmo_common as U  # noqa: E402

TASK = '/home/thsxw/cl131/cl1005_multiobj/womd'
FORMAL = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20'
STANDIN = '/mnt/evo/thsxw/cl436_a_dev35_02'
CFG_SHA = {'real': None, 'standin': 'be3f20f36e46ff5b2f56ab7b981e5e2457866967ba7dcb0b60780d8bbbe6a40a'}
EV = '/mnt/evo/thsxw/womd_eval/formal_v1'
CK = {'20261006': '6857f4393a3c3301e41baed28f105e649e34d89e7ce7b8bc362d8809613fe567',
      '20261007': '980bb3dc41051df222b9a5234807eb039e18cac84e6d9aecc5d87e169f7cb67d',
      '20261008': '240f55a9597592490e21ed548f21d09f71cc95c390746cc15467f2db9bb7b5a5'}
R3 = [EV + '/phase_b_r3/B0_READY.json', '5fd9931d51d977ab7f517218b7486740d0d464fa8947c067e49040786926d65f']
S3 = [EV + '/phase_b_s3/B0_READY.json', '4a06e3837f3de75c802430867b20b6d8f6565fdd2e9f14e962d6695ffe303e39']
BD = [EV + '/CONFIG_DIFF_CL250.json', '65884be38ac87af1aeb0666e8cb00b1fe4e6380deadd918fba6f5babeca4746e']
BS = [EV + '/phase_b_s3/CONFIG_BIND_20261008.json', 'eef799d5981a25eb29e5d220bf7a53a7197872d0029331fb2102a93626744a99']
DESIGN = '20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e'


def ref(p):
    return [p, U.sha_file(p)]


def products(root):
    return {'thresholds': ref(root + '/joint/THRESHOLDS.json'), 'index_receipt': ref(root + '/shared/INDEX_RECEIPT.json'),
            'final_ids': ref(root + '/seed/20261006/FINAL_IDS.json'),
            'seeds': {s: {'arm_gains': ref('%s/seed/%s/ARM_GAINS.csv' % (root, s)), 'aggregates': ref('%s/seed/%s/SEED_AGGREGATES.json' % (root, s)),
                          'projection_sign': ref('%s/seed/%s/PROJECTION_SIGN.json' % (root, s))} for s in CK}}


def main():
    out, free = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
    with open(FORMAL + '/bindings/config.json', encoding='utf-8') as f:
        reg = json.load(f)
    reg_sha = U.sha_file(FORMAL + '/bindings/config.json')
    import womdr
    from cl162 import core as PC
    from womdr import release as REL
    pkg = os.path.dirname(os.path.dirname(os.path.abspath(womdr.__file__)))
    tree = REL.code_tree(pkg)
    files = {'registered_reader_config': [FORMAL + '/bindings/config.json', reg_sha]}
    base = {k: reg[k] for k in ('cache', 'ledgers', 'folds', 'history', 's0_features')}
    fr = reg['formal_root']
    base.update(
        stage0=[os.path.join(fr, reg['stage0'][0]), reg['stage0'][1]], excluded=[os.path.join(fr, reg['excluded'][0]), reg['excluded'][1]],
        sources=files, code={f: U.sha_file(os.path.join(HERE, f)) for f in U.FILES}, reader_pkg=pkg,
        reader_tree_sha256=hashlib.sha256(json.dumps(tree, sort_keys=True).encode()).hexdigest(), cl162_core_sha256=U.sha_file(PC.__file__),
        numpy=np.__version__, python=sys.version.split()[0], design_sha256=DESIGN, tol_m=1e-3, gpu=0,
        deny=[EV + '/converted', STANDIN, FORMAL],
        child={'tools': '/home/thsxw/cl131/formal_s20261008/code', 'tools_sha256': '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26',
               'unitraj_root': reg['real']['unitraj_root'], 'cache': reg['cache']['dir'], 'cache_index_sha256': reg['cache']['index_sha256'],
               'batch_size': 128, 'seeds': {'20261006': {'b0_ready': R3, 'binds': BD, 'checkpoint_sha256': CK['20261006']},
                                             '20261007': {'b0_ready': R3, 'binds': BD, 'checkpoint_sha256': CK['20261007']},
                                             '20261008': {'b0_ready': S3, 'binds': BS, 'checkpoint_sha256': CK['20261008']}}})
    os.makedirs(out, exist_ok=True)

    def write(name, cfg):
        p = os.path.join(out, name)
        U.put_json(p, cfg)
        print(U.sha_file(p), p)
    if free is None:
        write('config_free.json', dict(base, mode='free'))
        return 0
    with open(os.path.join(free, 'FREE.json'), encoding='utf-8') as f:
        fd = json.load(f)
    if fd['pass'] is not True:
        raise SystemExit('label-free stage did not pass')
    with open(STANDIN + '/bindings/cl893/config.json', encoding='utf-8') as f:
        sreg = json.load(f)
    if U.sha_file(STANDIN + '/bindings/cl893/config.json') != CFG_SHA['standin']:
        raise SystemExit('stand-in config digest')
    if any(sreg[k] != reg[k] for k in ('cache', 'ledgers', 'folds', 'history', 's0_features', 'stage0', 'excluded')):
        raise SystemExit('stand-in and formal label-free inputs differ')
    common = dict(base, task_root=TASK, workers=1, budget={'disk_bytes': 2_000_000_000, 'ram_bytes': 25_769_803_776}, max_restarts=3,
                  backoff_seconds=20, warmup_stride=100, free={s: ref(os.path.join(free, 'RANDDEL_%s.npz' % s)) for s in CK},
                  free_receipt=ref(os.path.join(free, 'FREE.json')))
    write('config_standin.json', dict(common, mode='standin', products=products(STANDIN + '/run'), standin_truth=sreg['standin_truth'],
                                      access_log=TASK + '/rehearsal/ACCESS_LOG_REHEARSAL.jsonl'))
    write('config_real.json', dict(common, mode='real', products=products(FORMAL + '/run-root'), real=reg['real'],
                                   access_log=TASK + '/formal/ACCESS_LOG_WOMD_MULTI.jsonl'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
